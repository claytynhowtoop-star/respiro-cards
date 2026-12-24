const fs=require('fs');const src=fs.readFileSync('rescisao.html','utf8').match(/CDATA\[([\s\S]*?)\/\/\]\]>/)[1];
const el=()=>({addEventListener(){},value:'sjc',innerHTML:'',hidden:false});global.window={};global.document={getElementById:el};eval(src);
const b={sal:4000,adm:'2021-03-01',fim:'2026-12-10',fv:1,dep:0,ad:0,fg:25000};
const t=(n,o,e)=>{const r=window.lrCalc({...b,...o});console.log(Math.abs(r.liq-e)<.02?'OK ':'ERRO',n,r.liq,'esperado',e,r.L.map(x=>x[1]+' '+x[2]).join(' | '),'desc',r.X.map(x=>x[2]).join('/'),'multa',r.multa)};
t('artigo sem justa causa',{tipo:'sjc',av:'ind'},21380.28);
t('artigo acordo',{tipo:'aco',av:'ind'},17642.50);
// contas à mão
t('justa causa: 1333.33+5333.33-100',{tipo:'jc',av:''},6566.66);
t('pedido, nao cumpriu: 1333.33+4000(12/12? 10dias dez nao conta=11/12 3666.67)+5333.33+9/12*4000*4/3=4000 - 100 - inss(3666.67)=328.60 - 4000',{tipo:'ped',av:'nao'},1333.33+3666.67+5333.33+4000-100-328.60-4000);
t('6000: 13o cheio 31/12, IR do artigo 385.10 em cada',{tipo:'ped',av:'trab',sal:6000,adm:'2026-01-01',fim:'2026-12-31',fv:0},17946.78);
t('experiencia 90 dias',{tipo:'exp',av:'',sal:1621,adm:'2026-09-01',fim:'2026-11-29',fv:0,fg:0},2364.64);
t('admissao dia 31',{tipo:'ped',av:'trab',sal:3000,adm:'2026-01-31',fim:'2026-02-28',fv:0,fg:0},3315.98);
