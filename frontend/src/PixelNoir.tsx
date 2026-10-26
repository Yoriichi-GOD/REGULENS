import {useState} from 'react';
import {useLocation} from 'react-router-dom';
import {ChevronDown,ChevronUp,ShieldCheck} from 'lucide-react';

export const NOIR_ASSETS='/regulens/pixel-noir';

// Decorations live outside all evidence, inputs and operational content.
const routeArt:Record<string,string>={
  '/applications':'04-wax-sealed-dossier.png',
  '/queue':'07-filebox-clock-and-ink.png',
  '/rulebook':'02-standing-rulebooks.png',
  '/benchmarks':'01-ivy-book-stack.png',
};
export function RouteArtwork(){
  const {pathname}=useLocation();const file=routeArt[pathname];
  return file?<img className="route-art decorative-art" src={`${NOIR_ASSETS}/sprites/${file}`} alt="" aria-hidden="true" decoding="async"/>:null;
}
export function SceneHeader(){
  const {pathname}=useLocation();
  const dense=/^\/(applications|intelligence)\//.test(pathname);
  const [collapsed,setCollapsed]=useState(()=>sessionStorage.getItem('regulens-scene-collapsed')==='true');
  const toggle=()=>{setCollapsed(!collapsed);sessionStorage.setItem('regulens-scene-collapsed',String(!collapsed));};
  return <section className={`archive-scene ${dense?'compact':''} ${collapsed?'collapsed':''}`} aria-label="Pixel Noir archive atmosphere">
    {!collapsed&&<div className="scene-art" aria-hidden="true"><img className="decorative-art" src={`${NOIR_ASSETS}/moonlit-cherry-blossom-study.png`} alt="" aria-hidden="true" fetchPriority="high"/><div className="scene-fade"/></div>}
    <div className="scene-caption"><span className="pixel-overline">REGULENS / PIXEL NOIR</span><span className="scene-description">The night archive</span></div>
    <div className="scene-controls"><span className="scene-disclosure"><ShieldCheck size={13}/> No government endorsement</span><button type="button" className="scene-toggle" onClick={toggle} aria-expanded={!collapsed} aria-label={collapsed?'Expand archive illustration':'Collapse archive illustration'}>{collapsed?<ChevronDown size={14}/>:<ChevronUp size={14}/>}<span>{collapsed?'Show scene':'Focus mode'}</span></button></div>
  </section>;
}
