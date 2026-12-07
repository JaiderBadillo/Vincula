import { computeProfileStrength } from '../../../../frontend/src/hooks/useProfile.js'
import { writeFileSync } from 'node:fs'
const rows=[
 ["vacío",{},0],["con hoja de vida",{cvs:[{}]},20],
 ["cuatro habilidades",{skills:["a","b","c","d"]},0],
 ["cinco habilidades y CV",{skills:["a","b","c","d","e"],cvs:[{}]},35]
].map(([escenario,perfil,esperado])=>({escenario,esperado,obtenido:computeProfileStrength(perfil).score}))
writeFileSync(new URL('../trazas/puntaje.json',import.meta.url),JSON.stringify(rows,null,2))

