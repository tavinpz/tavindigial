// lt-visita — recebe o resumo de uma visita à página de vendas (low ticket) e grava em lt_visitas.
// Público (sem JWT): a página manda por sendBeacon. Não recebe dado pessoal: só tempo, rolagem,
// seções vistas, cliques (cada botão com nome próprio, na ordem) e de qual anúncio veio (utm). Robôs e pacotes malformados são ignorados.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "content-type",
};
const nada = () => new Response(null, { status: 204, headers: cors });
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const txt = (v: unknown, n: number) => (typeof v === "string" && v.trim() ? v.trim().slice(0, n) : null);
const int = (v: unknown, max: number) => Math.max(0, Math.min(max, Math.round(Number(v) || 0)));

Deno.serve(async (req) => {
  if (req.method !== "POST") return nada();
  const ua = req.headers.get("user-agent") ?? "";
  if (/bot|crawl|spider|facebookexternalhit|meta-external|whatsapp|headless|preview|slurp|bingpreview|python|curl|wget|lighthouse|pagespeed/i.test(ua)) return nada();

  let b: Record<string, unknown> = {};
  try {
    const cru = await req.text();
    if (!cru || cru.length > 12000) return nada();
    b = JSON.parse(cru);
  } catch { return nada(); }

  const sid = String(b.sid ?? "");
  const oferta = String(b.oferta ?? "");
  if (!UUID.test(sid) || !/^[a-z0-9-]{3,40}$/.test(oferta)) return nada();

  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: o } = await db.from("lt_ofertas").select("id").eq("id", oferta).maybeSingle();
  if (!o) return nada();
  const { data: antes } = await db.from("lt_visitas").select("tempo_s,rolagem,usou_teste,foi_checkout,secoes,trilha").eq("sid", sid).maybeSingle();

  const secoes = (Array.isArray(b.sec) ? b.sec : []).slice(0, 24)
    .filter((x) => Array.isArray(x) && typeof x[0] === "string" && /^[a-z0-9-]{1,24}$/.test(x[0]))
    .map((x) => [x[0], int(x[1], 86400)]);
  const guardadas = Array.isArray(antes?.secoes) ? antes.secoes : [];
  const secoesFinal = secoes.length >= guardadas.length ? secoes : guardadas;
  const cliques: Record<string, number> = {};
  if (b.cl && typeof b.cl === "object") {
    for (const [k, v] of Object.entries(b.cl as Record<string, unknown>).slice(0, 60)) {
      if (/^[a-z0-9_-]{1,32}$/.test(k)) cliques[k] = int(v, 999);
    }
  }
  // trilha: cada clique na ordem em que aconteceu, [nome do botão, segundo da visita]
  const trilha = (Array.isArray(b.tr) ? b.tr : []).slice(0, 60)
    .filter((x) => Array.isArray(x) && typeof x[0] === "string" && /^[a-z0-9_-]{1,32}$/.test(x[0]))
    .map((x) => [x[0], int(x[1], 86400)]);
  const trilhaGuardada = Array.isArray(antes?.trilha) ? antes.trilha : [];
  const trilhaFinal = trilha.length >= trilhaGuardada.length ? trilha : trilhaGuardada;
  const largura = int(b.w, 10000);

  await db.from("lt_visitas").upsert({
    sid,
    oferta,
    pagina: txt(b.pagina, 120),
    utm_source: txt(b.us, 60),
    utm_medium: txt(b.um, 60),
    utm_campaign: txt(b.uc, 120),
    utm_content: txt(b.ut, 120),
    veio_de_anuncio: b.fb === true,
    referencia: txt(b.ref, 80),
    dispositivo: largura && largura < 760 ? "celular" : "computador",
    largura,
    altura: int(b.h, 10000),
    tempo_s: Math.max(int(b.t, 86400), antes?.tempo_s ?? 0),
    rolagem: Math.max(int(b.r, 100), antes?.rolagem ?? 0),
    secoes: secoesFinal,
    ultima_secao: secoesFinal.length ? secoesFinal[secoesFinal.length - 1][0] : null,
    cliques,
    trilha: trilhaFinal,
    usou_teste: b.teste === true || antes?.usou_teste === true,
    foi_checkout: txt(b.ck, 32) ?? antes?.foi_checkout ?? null,
    interno: b.eu === true,
    ua: ua.slice(0, 200),
    atualizado_em: new Date().toISOString(),
  }, { onConflict: "sid" });

  return nada();
});
