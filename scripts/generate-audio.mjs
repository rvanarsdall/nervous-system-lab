import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
import {homedir} from 'node:os';
const root=new URL('../',import.meta.url);
const clips=JSON.parse(readFileSync(new URL('src/data/lessons.json',root)));
const config=JSON.parse(readFileSync(`${homedir()}/.config/codezone-media/elevenlabs.json`));
const status=JSON.parse(readFileSync(`${homedir()}/.config/codezone-media/elevenlabs-status.json`));
const voice=status.voices.find(v=>v.name==='Rob Clone');if(!voice)throw Error('Voice unavailable');
mkdirSync(new URL('public/audio',root),{recursive:true});
let cursor=0;let errors=0;
async function worker(){while(cursor<clips.length){const clip=clips[cursor++];const file=new URL(`public/audio/${clip.id}.mp3`,root);if(existsSync(file)&&!process.argv.includes('--force'))continue;
let success=false;for(let attempt=0;attempt<3&&!success;attempt++){try{const r=await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voice.voice_id}`,{method:'POST',headers:{'xi-api-key':config.api_key,'Content-Type':'application/json'},body:JSON.stringify({text:clip.script,model_id:'eleven_v3',voice_settings:{stability:.5,similarity_boost:.78,speed:1.12}})});if(!r.ok)throw Error(`HTTP ${r.status}: ${(await r.text()).slice(0,180)}`);writeFileSync(file,Buffer.from(await r.arrayBuffer()));console.log(`${clip.id}: generated`);success=true;}catch(e){console.log(`${clip.id}: attempt ${attempt+1}: ${e.message}`);if(attempt<2)await new Promise(r=>setTimeout(r,3000));}}if(!success)errors++;}}
await Promise.all([worker(),worker(),worker()]);if(errors)throw Error(`${errors} clips failed`);
