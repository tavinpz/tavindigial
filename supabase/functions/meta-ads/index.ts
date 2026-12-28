// meta-ads — liga a conta de anúncios do Meta à área Low ticket do painel.
//   { acao: "status" }                      → está conectado? qual conta? quando foi a última leitura?
//   { acao: "conectar", conta, token }      → confere o token na conta e guarda em app_config (nunca no código)
//   { acao: "desconectar" }                 → apaga o token guardado
//   { acao: "sincronizar", oferta, dias }   → lê gasto, cliques e compras por anúncio e por dia e grava em lt_meta_dia
// A campanha entra na oferta pelo nome: o trecho salvo em lt_ofertas.meta_filtro precisa estar no nome da campanha.
// Só admin do painel chama (mesma checagem das outras funções).
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "content-type, apikey, authorization, x-client-info, x-ingest-token",
};
const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json" } });

const VERSAO = "v23.0";
const K = { token: "meta_ads_token", conta: "meta_ads_conta", nome: "meta_ads_conta_nome", moeda: "meta_ads_moeda", sync: "meta_ads_sync" };
type Acao = { action_type: string; value: string };

async function graph(caminho: string, params: Record<string, string>, token: string) {
  const r = await fetch(`https://graph.facebook.com/${VERSAO}/${caminho}?${new URLSearchParams({ ...params, access_token: token })}`);
  const d = await r.json().catch(() => ({}));
  if (!r.ok || d.error) throw new Error(d.error?.error_user_msg || d.error?.message || `HTTP ${r.status}`);
  return d;
}
// A mesma compra aparece em vários tipos de ação: usa o primeiro que existir, para não contar duas vezes
const pegar = (lista: Acao[] | undefined, tipos: string[]) => {
  for (const t of tipos) { const a = (lista ?? []).find((x) => x.action_type === t); if (a) return Number(a.value) || 0; }
  return 0;
};
const COMPRA = ["purchase", "omni_purchase", "offsite_conversion.fb_pixel_purchase"];
const CHECKOUT = ["initiate_checkout", "omni_initiated_checkout", "offsite_conversion.fb_pixel_initiate_checkout"];
const LP = ["landing_page_view", "omni_landing_page_view"];
const dia = (d: Date) => d.toLocaleDateString("en-CA", { timeZone: "America/Sao_Paulo" });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
  if (req.method !== "POST") return json(405, { ok: false });
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  let autorizado = false;
  const { data: tk } = await db.from("app_config").select("value").eq("key", "ingest_token").maybeSingle();
  if (tk && req.headers.get("x-ingest-token") === tk.value) autorizado = true;
  const auth = req.headers.get("authorization") ?? "";
  if (!autorizado && auth.startsWith("Bearer ")) {
    const u = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
    const { data } = await u.rpc("is_admin");
    autorizado = data === true;
  }
  if (!autorizado) return json(401, { ok: false, erro: "não autorizado" });

  const body = await req.json().catch(() => ({}));
  const { data: linhas } = await db.from("app_config").select("key,value,updated_at").in("key", Object.values(K));
  const cfg = Object.fromEntries((linhas ?? []).map((r: { key: string; value: string }) => [r.key, r.value])) as Record<string, string>;
  const salvar = (key: string, value: string) => db.from("app_config").upsert({ key, value, updated_at: new Date().toISOString() }, { onConflict: "key" });
  const status = () => ({ conectado: !!cfg[K.token] && !!cfg[K.conta], conta: cfg[K.conta] ?? null, conta_nome: cfg[K.nome] ?? null, moeda: cfg[K.moeda] ?? null, ultima_leitura: cfg[K.sync] ?? null });

  if (body.acao === "status") return json(200, { ok: true, ...status() });

  if (body.acao === "conectar") {
    const conta = String(body.conta ?? "").replace(/^act_/, "").replace(/\D/g, "");
    const token = String(body.token ?? "").trim();
    if (!conta || token.length < 20) return json(400, { ok: false, erro: "Informe o ID da conta de anúncios (só números) e o token." });
    try {
      const c = await graph(`act_${conta}`, { fields: "name,currency,account_status" }, token);
      await Promise.all([salvar(K.token, token), salvar(K.conta, conta), salvar(K.nome, String(c.name ?? "")), salvar(K.moeda, String(c.currency ?? ""))]);
      return json(200, { ok: true, conectado: true, conta, conta_nome: c.name ?? null, moeda: c.currency ?? null, ultima_leitura: cfg[K.sync] ?? null });
    } catch (e) {
      return json(200, { ok: false, erro: `O Meta recusou: ${(e as Error).message}` });
    }
  }

  if (body.acao === "desconectar") {
    await db.from("app_config").delete().in("key", [K.token, K.conta, K.nome, K.moeda]);
    return json(200, { ok: true, conectado: false });
  }

  if (body.acao === "sincronizar") {
    if (!status().conectado) return json(200, { ok: false, erro: "Conecte a conta de anúncios primeiro." });
    const oferta = String(body.oferta ?? "");
    if (!/^[a-z0-9-]+$/.test(oferta)) return json(400, { ok: false, erro: "oferta inválida" });
    const { data: o } = await db.from("lt_ofertas").select("id,meta_filtro").eq("id", oferta).maybeSingle();
    if (!o) return json(404, { ok: false, erro: "oferta não encontrada" });
    const filtro = String(o.meta_filtro ?? "").trim();
    if (!filtro) return json(200, { ok: false, erro: "Diga qual trecho do nome da campanha identifica esta oferta." });
    const dias = Math.min(90, Math.max(1, Number(body.dias) || 28));
    const ate = new Date(), desde = new Date(Date.now() - (dias - 1) * 86400000);
    try {
      const registros: Record<string, unknown>[] = [];
      let apos = "";
      for (let pagina = 0; pagina < 20; pagina++) {
        const d = await graph(`act_${cfg[K.conta]}/insights`, {
          level: "ad", time_increment: "1", limit: "500",
          time_range: JSON.stringify({ since: dia(desde), until: dia(ate) }),
          fields: "ad_id,ad_name,adset_name,campaign_name,spend,impressions,inline_link_clicks,actions,action_values",
          filtering: JSON.stringify([{ field: "campaign.name", operator: "CONTAIN", value: filtro }]),
          ...(apos ? { after: apos } : {}),
        }, cfg[K.token]);
        for (const r of d.data ?? []) {
          registros.push({
            oferta, dia: r.date_start, ad_id: String(r.ad_id), ad_nome: r.ad_name ?? null, conjunto: r.adset_name ?? null, campanha: r.campaign_name ?? null,
            gasto: Number(r.spend) || 0, impressoes: Number(r.impressions) || 0, cliques: Number(r.inline_link_clicks) || 0,
            lp_views: pegar(r.actions, LP), checkouts: pegar(r.actions, CHECKOUT), compras: pegar(r.actions, COMPRA),
            valor_compras: pegar(r.action_values, COMPRA), atualizado_em: new Date().toISOString(),
          });
        }
        apos = d.paging?.next ? String(d.paging?.cursors?.after ?? "") : "";
        if (!apos) break;
      }
      for (let i = 0; i < registros.length; i += 500) {
        const { error } = await db.from("lt_meta_dia").upsert(registros.slice(i, i + 500), { onConflict: "oferta,dia,ad_id" });
        if (error) throw new Error(error.message);
      }
      const agora = new Date().toISOString();
      await salvar(K.sync, agora);
      return json(200, { ok: true, linhas: registros.length, dias, ultima_leitura: agora });
    } catch (e) {
      return json(200, { ok: false, erro: `Leitura do Meta falhou: ${(e as Error).message}` });
    }
  }

  return json(400, { ok: false, erro: "ação desconhecida" });
});
