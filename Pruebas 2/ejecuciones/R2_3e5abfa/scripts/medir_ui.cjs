const fs=require("node:fs")
const path=require("node:path")
const {chromium}=require(process.argv[2])
const url=process.argv[3], out=process.argv[4]
;(async()=>{
  for(const [name,channel] of [["Chromium",undefined],["Chrome","chrome"],["Edge","msedge"]]){
    let browser
    const rows=[]
    try{
      browser=await chromium.launch({headless:true,channel,args:["--disable-gpu","--disable-dev-shm-usage"],timeout:12000})
      for(const width of [320,768,1440]){
        const ctx=await browser.newContext({viewport:{width,height:900}})
        await ctx.route("**/*",route=>new URL(route.request().url()).origin===url?route.continue():route.abort())
        const p=await ctx.newPage()
        p.setDefaultTimeout(6500)
        for(const route of ["/login","/registro-egresado"]){
          for(let i=1;i<=(route==="/login"?10:1);i++){
            const row={navegador:name,version:browser.version(),ancho:width,ruta:route,repeticion:i}
            const errors=[]
            const listen=e=>errors.push(e.name)
            p.on("pageerror",listen)
            try{
              await p.goto(url+route,{waitUntil:"domcontentloaded"})
              await p.locator("form input").first().waitFor({state:"visible"})
              row.resultado=await p.evaluate(async()=>{
                await new Promise(requestAnimationFrame)
                return {ms:performance.now(),ancho:innerWidth,documento:document.documentElement.scrollWidth,campos:document.querySelectorAll("form input").length,titulo:document.querySelector("h1,h2")?.textContent}
              })
              if(i===1){
                await p.keyboard.press("Tab")
                row.primer_foco=await p.evaluate(()=>document.activeElement.tagName)
                const cdp=await ctx.newCDPSession(p)
                const {nodes}=await cdp.send("Accessibility.getFullAXTree")
                row.controles_sin_nombre=nodes.filter(n=>!n.ignored&&["textbox","button","checkbox","combobox"].includes(n.role?.value)&&!n.name?.value).map(n=>n.role.value)
                row.captura="capturas/"+name+"_"+route.slice(1)+"_"+width+".png"
                await p.screenshot({path:path.join(out,row.captura)})
              }
            }catch(e){row.error=e.name}
            p.removeListener("pageerror",listen)
            row.errores_js=errors
            rows.push(row)
          }
        }
        await ctx.close()
      }
    }catch(e){fs.writeFileSync(path.join(out,"logs",name+"_playwright.txt"),e.name+"\n"+e.message.split("\n").slice(0,4).join("\n"))}
    finally{
      if(browser) await browser.close()
      if(rows.length) fs.writeFileSync(path.join(out,"trazas",name+".json"),JSON.stringify(rows,null,2))
    }
  }
})().catch(e=>{console.error(e.name);process.exitCode=1})

