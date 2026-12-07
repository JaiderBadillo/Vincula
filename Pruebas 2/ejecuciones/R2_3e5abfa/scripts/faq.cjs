const fs=require("node:fs"),path=require("node:path")
const [mod,site,api,program,out]=process.argv.slice(2)
const {chromium}=require(mod)
;(async()=>{
 const b=await chromium.launch({channel:"chrome",headless:true})
 const rows=[]
 try{
  for(const role of ["egresado_a","reclutador","admin_empresa","admin_ies","asesor_ies","super"]){
   const ctx=await b.newContext({viewport:{width:1440,height:900}})
   const p=await ctx.newPage();p.setDefaultTimeout(4000)
   await ctx.route("**/*",r=>[site,api].includes(new URL(r.request().url()).origin)?r.continue():r.abort())
   let etapa="inicio"
   const row={role}
   try{
    await p.goto(site+"/login")
    await p.locator("#login-email").fill("u_"+role+"@prueba.example.com")
    await p.locator("#login-password").fill(process.env.QA_CLAVE_SINTETICA)
    await p.locator("button[type=submit]").click()
    await p.waitForURL(u=>u.pathname!=="/login")
    etapa="menú de usuario"
    await p.getByRole("button",{name:/Menú de usuario/i}).first().click()
    etapa="Configuración"
    await p.getByText("Configuración",{exact:true}).last().click()
    etapa="Ayuda"
    await p.getByText("Ayuda",{exact:true}).last().click()
    etapa="acordeón"
    const first=p.locator("details summary").first()
    await first.focus();const pre=await first.evaluate(n=>n.parentElement.open)
    await p.keyboard.press("Enter");const open=await first.evaluate(n=>n.parentElement.open)
    await p.keyboard.press("Space");const closed=await first.evaluate(n=>!n.parentElement.open)
    Object.assign(row,{abierto:open,cerrado:closed,pregunta:await first.innerText(),correcto:!pre&&open&&closed})
    if(role==="egresado_a") await p.screenshot({path:path.join(out,"capturas","faq_egresado.png")})
   }catch(e){Object.assign(row,{etapa,error:e.name,correcto:null})}
   rows.push(row);await ctx.close()
  }
 }finally{await b.close();fs.writeFileSync(path.join(out,"trazas","faq.json"),JSON.stringify(rows,null,2))}
})().catch(e=>{console.error(e.name);process.exitCode=1})

