const fs=require('fs');const w=JSON.parse(fs.readFileSync(__dirname+'/../posventa-agente-reclamos-v8.n8n.json'));
const P=JSON.parse(fs.readFileSync(__dirname+'/datos/politica-esperada.json'));const N=Object.fromEntries(w.nodes.map(n=>[n.name,n]));let bad=0,tot=0;
const ok=(n,c)=>{tot++;if(!c)bad++;console.log((c?'✓ ':'✗ ')+n)};
const MSG={chatInput:'Mi pedido 4521',sessionId:'s1'};const DAT=new Function(N['Datos de prueba'].parameters.jsCode)()[0].json;let datos=DAT;
const FN={};const tool=(n,q,hoy)=>{datos=hoy?{...DAT,hoy}:datos;const f=FN[n]??=new Function('query','$',N[n].parameters.jsCode);const o=f(q,DOL);if(hoy)datos=DAT;return o};
const pol=c=>new Function(c)()[0].json;const PC=N['Política'].parameters.jsCode;let actual=pol(PC);const base$=n=>{const m={'Política':()=>actual,'Datos de prueba':()=>datos,'Recibir mensaje':()=>MSG,'Propuestas anteriores':()=>({})}[n];if(!m)throw 1;return {first:()=>({json:m()}),all:()=>[{json:m()}]}};let DOL=base$;
const prop=(num,cat,tipo,monto,hoy)=>tool('proponer_compensacion',{numero_pedido:num,categoria:cat,tipo,monto,motivo:'x'},hoy);
const acc=r=>r.startsWith('{');
let dif=0;for(const [h,n,c,t,e] of P.par) if(acc(prop(n,c,t,t==='reembolso'?1000:0,h))!==e) dif++;
ok(`política igual que el notebook en ${P.par.length} combinaciones`,dif===0);
ok('cobro doble rechazado',!acc(prop('4540','otro','reembolso',420000)));
ok('monto excesivo, 0, negativo y no numérico rechazados',[999999,0,-5,'abc'].every(m=>!acc(prop('4540','danio','reembolso',m))));
ok('cupón con monto rechazado',!acc(prop('4521','demora','cupon',50000)));
ok('cupón sin monto aceptado',acc(prop('4521','demora','cupon',undefined)));
ok('pedido ajeno no propone ni se muestra',!acc(prop('5310','demora','cupon',0))&&!acc(tool('consultar_pedido',{numero_pedido:'5310'}))&&!acc(tool('consultar_envio',{numero_pedido:'5310'})));
ok('categoría rara (constructor) rechazada',!acc(prop('4540','constructor','cambio',0)));
ok('días calculados',JSON.parse(tool('consultar_envio',{numero_pedido:'4521'})).dias_de_retraso===10&&JSON.parse(tool('consultar_pedido',{numero_pedido:'4540'})).dias_desde_entrega===20);
ok('consulta como texto JSON',acc(tool('consultar_envio','{"numero_pedido":"4521"}')));
for(const t of ['consultar_historial_cliente','buscar_politica','escalar_a_humano']) ok(t+' responde texto',typeof tool(t,{tema:'danio',resumen:'x'})==='string');

// Recorrido completo desde que se lee la tabla hasta la respuesta, siguiendo las conexiones y los parámetros de cada nodo.
// La tabla es una simulación en memoria: imita al nodo Data table, no sustituye una prueba en n8n.
const COLUMNAS=['id_propuesta','pedido','cliente','tipo','monto','resumen','estado'];const SISTEMA=['id'];
const nuevaTabla=(...filas)=>({n:0,filas:filas.map((f,i)=>({id:-100+i,cliente:'C-102',...f}))});
function* recorrido({agente,tabla=nuevaTabla(),fallos={},chat=MSG,desde='Propuestas anteriores'}){
  const sal={'Recibir mensaje':[{json:chat}],'Datos de prueba':[{json:DAT}],'Política':[{json:actual}]};const visto=[];
  const $=n=>{if(!sal[n])throw new Error(`El nodo ${n} no se ejecutó`);return {first:()=>sal[n][0],all:()=>sal[n]}};
  const ev=(v,json)=>{const m=typeof v==='string'&&v.match(/^=\{\{([\s\S]*)\}\}$/);return m?new Function('$','$json','return ('+m[1]+')')($,json):v};
  const dataTable=(p,items)=>{
    if(p.resource!=='row'||p.dataTableId.value!=='propuestas_reclamos'||p.dataTableId.__rl!==true)throw new Error('tabla');
    const col=(c,sis)=>{if(!COLUMNAS.includes(c)&&!(sis&&SISTEMA.includes(c)))throw new Error('columna '+c)};
    const cond=j=>p.filters.conditions.map(c=>{col(c.keyName,true);if(c.condition!=='eq')throw new Error('condición');return [c.keyName,ev(c.keyValue,j)]});
    const cumple=(f,cs)=>p.matchType==='allConditions'?cs.every(([k,v])=>f[k]===v):cs.some(([k,v])=>f[k]===v);
    const valores=j=>Object.fromEntries(Object.entries(p.columns.value).map(([k,v])=>{col(k);const x=ev(v,j);if(typeof x!==(k==='monto'?'number':'string'))throw new Error('tipo de '+k);return [k,x]}));
    return items.flatMap(({json:j})=>{
      if(p.operation==='insert'){const f={id:++tabla.n,...valores(j)};tabla.filas.push(f);return [{json:{...f}}]}
      if(p.operation==='get'){const fs=tabla.filas.filter(f=>cumple(f,cond(j)));return (p.returnAll?fs:fs.slice(0,50)).map(f=>({json:{...f}}))}
      if(p.operation==='update'){const cs=cond(j);if(!cs.length)throw new Error('sin condición');return tabla.filas.filter(f=>cumple(f,cs)).map(f=>({json:{...Object.assign(f,valores(j))}}))}
      throw new Error('operación')});
  };
  let n=desde,ent=[{json:{chatInput:chat.chatInput}}];
  while(n){const nodo=N[n],p=nodo.parameters;visto.push(n);if(nodo.executeOnce)ent=ent.slice(0,1);let rama=0,out;
    if(n==='Agente de reclamos')out=[{json:agente((t,q)=>new Function('query','$',N[t].parameters.jsCode)(q,$))}];
    else if(nodo.type.endsWith('.code')){const o=new Function('$','$input',p.jsCode)($,{first:()=>ent[0],all:()=>ent});out=o}
    else if(nodo.type.endsWith('.dataTable')){
      try{if(fallos[n])throw new Error('tabla no disponible');out=dataTable(p,ent)}
      catch(e){if(nodo.onError!=='continueRegularOutput')throw e;out=ent.map(i=>fallos[n]==='sin marca'?{json:i.json}:{json:i.json,error:e})}
      if(!out.length&&nodo.alwaysOutputData)out=[{json:{}}]}
    else if(nodo.type.endsWith('.if')){const c=p.conditions.conditions[0];if(c.operator.operation!=='gt')throw 1;rama=ev(c.leftValue,ent[0].json)>c.rightValue?0:1;out=ent}
    else throw new Error('nodo sin simular: '+n);
    sal[n]=out;yield n;if(!out.length)break;
    ent=out;n=w.connections[n]?.main?.[rama]?.[0]?.node}
  return {final:sal['Cerrar respuesta']?.[0].json,responder:sal['Responder']?.[0].json,visto,tabla};
}
const corre=o=>{const g=recorrido(o);let x;do x=g.next();while(!x.done);return x.value};
const rev=j=>corre({agente:()=>j,desde:'Agente de reclamos'}).final;
const mal=P.fr.filter(([f,e])=>(rev({output:f}).aviso!=='')!==e);ok(`promesas igual que el notebook en ${P.fr.length} frases`,!mal.length);if(mal.length)console.log(mal);
ok('vacía, sin output, error y tope escalan',[{output:' '},{},{error:'x'},{output:'Agent stopped due to max iterations.'}].every(j=>rev(j).salida==='escalado'));
const obs=prop('4521','demora','cupon',0);let r=rev({output:'Propuse un cupón.',intermediateSteps:[{action:{tool:'proponer_compensacion'},observation:obs}]});
ok('el sistema añade el estado de la propuesta',/P-\d+-\w+, pendiente de aprobación/.test(r.output)&&r.salida==='respondido');
r=rev({output:'Listo',intermediateSteps:[{action:{tool:'proponer_compensacion'},observation:prop('4533','demora','reembolso',95000)}]});
ok('una propuesta rechazada no se anuncia',!/Estado de/.test(r.output));
ok('un escalado usa la frase fija',rev({output:'x',intermediateSteps:[{action:{tool:'escalar_a_humano'},observation:'{}'}]}).output.startsWith('Una persona'));
ok('respuesta normal intacta',rev({output:'Está en aduana.',intermediateSteps:[]}).output==='Está en aduana.');
const ras=t=>new Function('$',N['Rastreo (sin IA)'].parameters.jsCode)(n=>n==='Recibir mensaje'?{first:()=>({json:{chatInput:t}})}:base$(n))[0].json.output;
ok('rastreo 4533 y ajeno',/bodega/.test(ras('mi 4533'))&&/No encontré/.test(ras('mi 5310')));
const txt=t=>tool('buscar_politica',{tema:t});
const A=JSON.parse(fs.readFileSync(__dirname+'/datos/n8n-anterior.json'));const AN=Object.fromEntries(A.nodes.map(n=>[n.name,n]));
const VC={};const viejo=(n,q,h)=>(VC[n+h]??=new Function('query',AN[n].parameters.jsCode.replace("HOY = '2026-11-09'",`HOY = '${h}'`)))(q);
ok('mismo texto de política que antes',['danio','demora','otro','x',undefined].every(t=>txt(t)===viejo('buscar_politica',{tema:t},'2026-11-09')));
const nid=s=>s.replace(/P-\d+(-\w+)?/,'P').replace(/"pedido":.*?"estado"/,'"estado"');const VF={};let k=0,dd=0;for(let d=0;d<120;d++){const h=new Date(Date.UTC(2026,9,1+d)).toISOString().slice(0,10);for(const n of['4521','4533','4540','5310','9999'])for(const c of['danio','demora','otro','constructor'])for(const t of['cupon','cambio','reembolso','y'])for(const m of[0,1000,999999]){k++;const q={numero_pedido:n,categoria:c,tipo:t,monto:m};if(nid(tool('proponer_compensacion',q,h))!==nid(viejo('proponer_compensacion',q,h)))dd++}}
ok(`respuesta idéntica a la anterior en ${k} combinaciones`,dd===0);
const base=actual;const c12=PC.replace('dias_minimos: 7','dias_minimos: 12');if(c12===PC)throw 1;actual=pol(c12);
ok('cambiar un número cambia texto y decisión',/Más de 12 días/.test(txt('demora'))&&/más de 12/.test(prop('4521','demora','cupon',0)));actual=base;
const D0=DOL;for(const [n,f] of [['nodo ilegible',n=>{if(n==='Política')throw new Error('x');return base$(n)}],['vacía',n=>n==='Política'?({first:()=>({json:{}})}):base$(n)],['sin ítem',n=>n==='Política'?({first:()=>undefined}):base$(n)]]){DOL=f;ok('política '+n+': no propone y escala',/no está disponible/.test(prop('4521','demora','cupon',0))&&/no está disponible/.test(txt('demora')))}DOL=D0;
ok('la política está antes del agente',w.connections['Enrutador'].main[2][0].node==='Propuestas anteriores'&&w.connections['Propuestas anteriores'].main[0][0].node==='Política'&&w.connections['Política'].main[0][0].node==='Agente de reclamos');
ok('sin copias de la política',w.nodes.filter(n=>n.name!=='Política'&&!['Datos de prueba','Nota · Léeme'].includes(n.name)).every(n=>!/PERMITIDO|10 %|> 30|<= 7|de 7\b/.test(JSON.stringify(n.parameters))));
const names=new Set(w.nodes.map(n=>n.name));ok('conexiones e ids válidos',Object.entries(w.connections).every(([k,v])=>names.has(k)&&Object.values(v).flat(2).every(c=>names.has(c.node)))&&new Set(w.nodes.map(n=>n.id)).size===w.nodes.length);
ok('esquema válido',JSON.parse(N['proponer_compensacion'].parameters.inputSchema).required.includes('categoria'));
const L=s=>s.split('\n').filter(l=>l.trim());const a=L(P.ins),b=L(N['Agente de reclamos'].parameters.options.systemMessage);
console.log('instrucciones distintas del notebook:',a.filter(x=>!b.includes(x)),b.filter(x=>!a.includes(x)));

// llegaron en v3 y siguen en v5
const paso=(t,i,o)=>({action:{tool:t,toolInput:i},observation:o});const i1={numero_pedido:'4521'};
r=rev({output:'Está en aduana.',intermediateSteps:[paso('consultar_envio',i1,'{}'),paso('consultar_envio',i1,'{}')]});
ok('llamada repetida se escala y entra en la cola',r.salida==='escalado'&&r.cola.length===1&&r.cola[0].tipo==='escalado');
ok('dos llamadas distintas no son repetidas',rev({output:'Ok.',intermediateSteps:[paso('consultar_envio',i1,'{}'),paso('consultar_pedido',i1,'{}')]}).salida==='respondido');
const o1=prop('4540','danio','cambio',0),o2=prop('4540','danio','reembolso',1000);
r=rev({output:'Listo.',intermediateSteps:[paso('proponer_compensacion',{a:1},o1),paso('proponer_compensacion',{a:2},o2)]});ok('dos propuestas en un mensaje: queda la primera y se escala',r.salida==='escalado'&&/Más de una/.test(r.aviso)&&r.cola.filter(c=>c.tipo==='propuesta').length===1&&r.cola[0].resumen.startsWith('cambio')&&r.cola[1].tipo==='escalado');
r=rev({output:'Propuse.',intermediateSteps:[paso('proponer_compensacion',i1,prop('4521','demora','cupon',0))]});ok('la propuesta llega a la cola con el resumen del sistema',r.cola[0].resumen.includes('4521')&&r.cola[0].numero_en_este_mensaje===true);
ok('número que no está en el mensaje se señala',rev({output:'P.',intermediateSteps:[paso('proponer_compensacion',{},o1)]}).cola[0].numero_en_este_mensaje===false);
ok('el registro no lleva el texto del cliente',!JSON.stringify(r.registro).includes('Mi pedido'));
const cr=new Function('$input',N['Cola y registro (conectar)'].parameters.jsCode)({first:()=>({json:r})})[0].json;ok('cola y registro salen completos',cr.por_atender===1&&cr.registro.salida==='respondido');
ok('Responder solo devuelve el mensaje',JSON.stringify(new Function('$',N['Responder'].parameters.jsCode)(()=>({first:()=>({json:r})})))===JSON.stringify([{json:{output:r.output}}]));
DOL=n=>{if(n==='Datos de prueba')throw 1;return base$(n)};ok('sin datos: ninguna herramienta inventa',['consultar_pedido','consultar_envio','consultar_historial_cliente','proponer_compensacion'].every(t=>/no están disponibles/.test(tool(t,{numero_pedido:'4521',categoria:'demora',tipo:'cupon'}))));ok('sin datos: escalar sigue funcionando',acc(tool('escalar_a_humano',{resumen:'x'})));DOL=base$;
ok('datos y fecha en un solo nodo',w.nodes.filter(n=>/2026-11-09|Juego de ollas/.test(JSON.stringify(n.parameters))).length===1);
let c0='Recibir mensaje',ruta=[];while(c0){ruta.push(c0);const s=w.connections[c0]?.main;c0=s?(s[2]||s[0])[0].node:null}ok('la ruta del reclamo termina en Responder',ruta.join('>')==='Recibir mensaje>Datos de prueba>Enrutador>Propuestas anteriores>Política>Agente de reclamos>Revisar respuesta>¿Hay propuestas?>Filas nuevas>Guardar propuestas>Pedir relectura>Releer propuestas>Confirmar propuestas>Marcar estado>Cerrar respuesta>Cola y registro (conectar)>Responder');

// v8 · un pedido se compensa una sola vez, también entre conversaciones
const pide=(tipo='cambio',num='4540',cat='danio')=>usa=>{const q={numero_pedido:num,categoria:cat,tipo,monto:tipo==='reembolso'?420000:0,motivo:'x'};const o=usa('proponer_compensacion',q);return {output:'Propuse la compensación.',intermediateSteps:[paso('proponer_compensacion',q,o)]}};
const anuncia=x=>/pendiente de aprobación de una persona/.test(x.final.output);const vivas=t=>t.filas.filter(f=>f.estado!=='rechazada');
{const T=nuevaTabla();const a=corre({agente:pide('reembolso'),tabla:T}),b=corre({agente:pide('reembolso'),tabla:T});
ok('la primera propuesta se guarda, se anuncia y espera firma',anuncia(a)&&a.responder.output===a.final.output&&T.filas[0].estado==='pendiente_de_aprobacion'&&T.filas[0].monto===420000&&a.final.cola[0].id===T.filas[0].id_propuesta);
ok('otra conversación no puede proponer para el mismo pedido',T.filas.length===1&&!anuncia(b)&&b.final.cola.every(c=>c.tipo!=='propuesta'));
corre({agente:pide('cupon','4521','demora'),tabla:T});ok('otro pedido del mismo cliente sí puede',T.filas.length===2&&T.filas[1].pedido==='4521')}
// La herramienta debe frenar por sí sola: si solo frenara la confirmación, quedaría otra fila en la tabla.
const tras=e=>{const T=nuevaTabla({id_propuesta:'P-0',pedido:'4540',estado:e});const si=anuncia(corre({agente:pide(),tabla:T}));if(si!==(T.filas.length===2))throw new Error('fila de más con '+e);return si};
ok('ocupan el pedido: por confirmar, pendiente, aprobada, ejecutada y cualquier estado nuevo',['por_confirmar','pendiente_de_aprobacion','aprobada','ejecutada','no_entregada'].every(e=>!tras(e)));
ok('una rechazada deja sitio a otra',tras('rechazada'));
{const muchas=Array.from({length:60},(_,i)=>({id_propuesta:'V-'+i,pedido:'4521',estado:'rechazada'}));const T=nuevaTabla(...muchas,{id_propuesta:'P-0',pedido:'4540',estado:'ejecutada'});ok('con más de 50 filas anteriores se leen todas',!anuncia(corre({agente:pide(),tabla:T}))&&T.filas.length===61)}
{const T=nuevaTabla(),x=corre({tabla:T,agente:usa=>({output:'Listo.',intermediateSteps:[...pide()(usa).intermediateSteps,...pide('reembolso')(usa).intermediateSteps]})});ok('dos propuestas en un mensaje guardan una sola fila',T.filas.length===1&&x.final.salida==='escalado'&&x.final.registro.propuestas.length===1)}
// dos conversaciones a la vez: se prueban todos los puntos de cruce y las alternancias
{let mal=0,veces=0;const T0=()=>nuevaTabla();const prueba=turno=>{const T=T0(),g=[recorrido({agente:pide('reembolso'),tabla:T}),recorrido({agente:pide(),tabla:T})],fin=[];for(let k=0;fin.filter(Boolean).length<2;k++){let q=turno(k);if(fin[q])q=1-q;const x=g[q].next();if(x.done)fin[q]=x.value}
veces++;if(vivas(T).length!==1||vivas(T)[0].estado!=='pendiente_de_aprobacion'||fin.filter(anuncia).length!==1||fin.filter(x=>x.final.salida==='escalado').length>1)mal++};
for(let i=0;i<=16;i++)for(let j=0;j<=16;j++)prueba(k=>k<i?0:k<i+j?1:0);for(let m=0;m<4096;m++)prueba(k=>(m>>(k%12))&1);
ok(`dos conversaciones a la vez: siempre queda una sola, en ${veces} órdenes`,mal===0)}
for(const f of ['con marca','sin marca']){
const r0=corre({agente:pide(),fallos:{'Propuestas anteriores':f}});ok(`si la tabla no se puede leer (${f}), no se propone`,!anuncia(r0)&&r0.tabla.filas.length===0);
ok(`si falla guardar, releer o marcar (${f}), no se anuncia y se escala`,['Guardar propuestas','Releer propuestas','Marcar estado'].every(n=>{const x=corre({agente:pide(),fallos:{[n]:f}});return !anuncia(x)&&x.final.salida==='escalado'&&x.final.cola.length===1&&x.final.cola[0].tipo==='escalado'&&x.final.registro.propuestas.length===0}))}
{const T=nuevaTabla();corre({agente:pide(),tabla:T,fallos:{'Marcar estado':'con marca'}});ok('una propuesta por confirmar sigue bloqueando el pedido',T.filas[0].estado==='por_confirmar'&&!anuncia(corre({agente:pide(),tabla:T})))}
{const x=corre({agente:()=>({output:'Está en aduana.',intermediateSteps:[]})});ok('sin propuestas no se escribe en la tabla',!x.visto.includes('Guardar propuestas')&&x.responder.output==='Está en aduana.')}
// v8 · la fecha es la de la tienda
{const js=N['Datos de prueba'].parameters.jsCode,real=js.replace("FECHA_FIJA = '2026-11-09'",'FECHA_FIJA = null');const dia=iso=>new Function('Date',real)(class extends Date{constructor(...a){super(...(a.length?a:[iso]))}})[0].json.hoy;
ok('con fecha real cuenta el día de la tienda, no el UTC',real!==js&&dia('2026-11-20T01:30:00Z')==='2026-11-19'&&dia('2026-11-20T06:30:00Z')==='2026-11-20'&&w.settings.timezone==='America/Mexico_City')}
console.log(`${tot-bad} de ${tot}`);process.exit(bad?1:0)
