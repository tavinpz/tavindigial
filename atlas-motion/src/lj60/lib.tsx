import tempos from '../../public/lj60/tempos.json';
export * from '../u2/lib';
// quadro (relativo ao início do bloco) em que a fala i começa; com `palavra`, o quadro aproximado em que ela é dita
export const marca = (cena: string, i: number, palavra?: string) => {
  const b = (tempos as any).blocos.find((x: any) => x.cena === cena);
  const f = b.falas[i];
  let t = f.t;
  if (palavra) {
    const k = f.txt.toLowerCase().indexOf(palavra.toLowerCase());
    if (k >= 0) t += (f.d * k) / (f.txt.length + 1);
  }
  return Math.round((t - b.ini) * 30);
};
