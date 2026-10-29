export const ISSUE_SEVERITIES=['uncertain','critical','major','minor'];
export function normaliseReport(input={},data){const module=data.modules.find(m=>m.id===input.module)||data.modules[0],target=module.targets.find(t=>t.id===input.structure);return {module:module.id,structure:target?.id||null};}
export function parseReport(hash,data){return normaliseReport(Object.fromEntries(new URLSearchParams(hash.replace(/^#/,''))),data);}
export function correctionPacket(input,data,{createdAt,siteOrigin,release}){
 const context=normaliseReport(input,data),module=data.modules.find(m=>m.id===context.module),target=module.targets.find(t=>t.id===context.structure),description=String(input.description||'').trim(),evidence=String(input.evidence||'').trim();
 if(description.length<10)return {ok:false,error:'Describe the issue in at least 10 characters.'};if(description.length>4000||evidence.length>2000)return {ok:false,error:'Keep the description under 4,000 characters and supporting notes under 2,000.'};
 return {ok:true,packet:{schema:'human-atlas-correction-1',atlasVersion:release,createdAt,siteOrigin,context:{module:module.id,moduleTitle:module.title,structureId:target?.id||null,structureName:target?.name||null,reference:target?.reference||null,href:target?.href||module.href,...((target?.availability||module.availability)==='offline'?{availability:'offline'}:{})},reportedSeverity:ISSUE_SEVERITIES.includes(input.severity)?input.severity:'uncertain',description,supportingEvidence:evidence,reviewState:'reported_locally',submitted:false,expertApproval:false}};
}
