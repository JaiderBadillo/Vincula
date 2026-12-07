const fs=require("node:fs"),path=require("node:path")
const [mod,front,api,program,out]=process.argv.slice(2)
const {chromium}=require(mod)
;(async()=>{
 const b=await chromium.launch({channel:"chrome",headless:true})
 const rows=[],tablero=[]
 try{
  for(const [role,route,label] of [["admin_ies","/institucion/programas/"+program,"Resultados de los egresados"],["egresado","/dashboard/vacantes","Desarrollador"]]){
   const c=await b.newContext({viewport:{width:1440,height:900}})
   await c.route("**/*",r=>[front,api].includes(new URL(r.request().url()).origin)?r.continue():r.abort())
   const p=await c.newPage();p.setDefaultTimeout(9000)
   try{
    await p.goto(front+"/login")
    await p.locator("#login-email").fill("u_"+(role==="egresado"?"egresado_a":role)+"@prueba.example.com")
    await p.locator("#login-password").fill(process.env.QA_CLAVE_SINTETICA)
    await p.locator("button[type=submit]").click()
    await p.waitForURL(u=>u.pathname!=="/login")
    for(let i=1;i<=10;i++){
      const row={rol:role,ronda:i,navegador:b.version()}
      try{
        const responses={}
        const capture=response=>{
          const suffix=new URL(response.url()).pathname.split('/').pop()
          if (response.url().includes('/ia/trazabilidad/programas/') && ['resultados','pertinencia'].includes(suffix)) responses[suffix]=response
        }
        p.on('response',capture)
        try {
        await p.goto(front+route,{waitUntil:"domcontentloaded"})
        await p.getByText(label,{exact:false}).first().waitFor({state:"visible"})
        row.ms=await p.evaluate(async()=>{await new Promise(requestAnimationFrame);return performance.now()})
        row.correcto=true
        if(role==='admin_ies'){
          const extra={ronda:i, encabezado_ms:row.ms}
          try{
            const panel=p.locator('section').filter({has:p.getByRole('heading',{name:label,exact:true})}).last()
            const res=responses.resultados
            if(!res || !responses.pertinencia) throw Error('Respuesta ausente')
            const result=await res.json()
            if(!res.ok() || !responses.pertinencia.ok()) throw Error('Respuesta HTTP')
            if(result.total_postulaciones===0){
              await panel.getByText('Los egresados de este programa', {exact:false}).waitFor({state:'visible'})
            }else{
              for(const phase of result.embudo){
                const li=panel.getByRole('listitem').filter({has: p.getByText(phase.etiqueta,{exact:true})})
                await li.getByText(String(phase.postulaciones),{exact:true}).waitFor({state:'visible'})
              }
            }
            extra.datos_verificados_ms=await p.evaluate(async()=>{await new Promise(requestAnimationFrame);return performance.now()})
            extra.postulaciones=result.total_postulaciones
            extra.fases=result.embudo.length
            for(const [k,v] of Object.entries(responses)){
              await v.finished()
              const t=v.request().timing()
              extra[k+'_http_ms']=t.responseEnd-t.requestStart
            }
            extra.correcto=true
          }catch(e){extra.correcto=false;extra.error=e.message.split('\n')[0].slice(0,128)}
          tablero.push(extra)
        }
        if(i===1) await p.screenshot({path:path.join(out,"capturas","flujo_"+role+".png")})
      } finally {p.off('response',capture)}
      }catch(e){row.error=e.name;row.correcto=false}
      rows.push(row)
    }
   }catch(e){rows.push({rol:role,fase:"inicio de sesión",error:e.name,correcto:false})}
   await c.close()
  }
 }finally{await b.close();fs.writeFileSync(path.join(out,"trazas","tablero_datos.json"),JSON.stringify(tablero,null,2));fs.writeFileSync(path.join(out,"trazas","roles.json"),JSON.stringify(rows,null,2))}
})().catch(e=>{console.error(e.name);process.exitCode=1})

