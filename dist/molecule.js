/* The documented, pinned Mol* Viewer API; no remote PDB fetch at runtime. */
(() => {
  let viewer;
  const status=document.getElementById('molecule-status');
  const fail=()=>{document.getElementById('molecule-error').hidden=false;status.textContent='3D unavailable';document.querySelectorAll('.molecule-toolbar button').forEach(b=>b.disabled=true);};
  document.getElementById('molecule-retry').addEventListener('click',()=>location.reload());
  document.getElementById('rho-focus').addEventListener('click',()=>{
    viewer.structureInteractivity({action:'select'});
    viewer.structureInteractivity({elements:{auth_asym_id:'R'},action:'select'});
    viewer.structureInteractivity({elements:{auth_asym_id:'R'},action:'focus'});
    status.textContent='Author chain R · rhodopsin–b562 chimera';
  });
  document.getElementById('molecule-reset').addEventListener('click',()=>{
    viewer.structureInteractivity({action:'select'});
    viewer.plugin.managers.camera.reset();
    status.textContent='6CMO · full deposited research complex';
  });
  window.addEventListener('pagehide',()=>viewer?.dispose());
  (async()=>{
    try {
      viewer=await molstar.Viewer.create('molstar',{
        extensions:[],layoutIsExpanded:false,layoutShowControls:false,
        layoutShowRemoteState:false,layoutShowSequence:true,layoutShowLog:false,
        layoutShowLeftPanel:false,viewportShowExpand:false,viewportShowToggleFullscreen:false,
        viewportShowControls:false,viewportShowSettings:false,viewportShowAnimation:false,
        viewportShowSelectionMode:false,viewportShowScreenshotControls:false,
        viewportShowTrajectoryControls:false,viewportBackgroundColor:'#f7f8f2',
        volumeStreamingDisabled:true
      });
      await viewer.loadStructureFromUrl('assets/pathway/6cmo.cif','mmcif',false,{label:'6CMO · engineered rhodopsin–Gi complex'});
      document.querySelectorAll('.molecule-toolbar button').forEach(b=>b.disabled=false);
      status.textContent='6CMO · full deposited research complex';
      const canvas=document.querySelector('#molstar canvas');
      canvas?.addEventListener('webglcontextlost',event=>{event.preventDefault();fail();});
    } catch { fail(); }
  })();
})();
