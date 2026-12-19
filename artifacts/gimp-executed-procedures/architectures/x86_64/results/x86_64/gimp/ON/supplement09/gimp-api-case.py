# Executed by the installed GIMP Python batch interpreter; target plug-ins unchanged.
import json,traceback,hashlib,os
from pathlib import Path
from gi.repository import Gimp,Gio,Gegl
out=Path(os.environ['GIMP_CASE_RESULT']);case=os.environ['GIMP_CASE'];r={'case':case,'parameters':{},'images':[]}
def status(values):return values.index(0)
try:
    pdb=Gimp.get_pdb();image=Gimp.Image.new(64,64,Gimp.ImageBaseType.RGB)
    layer=Gimp.Layer.new(image,'Installed-test input',64,64,Gimp.ImageType.RGBA_IMAGE,100,Gimp.LayerMode.NORMAL);image.insert_layer(layer,None,0)
    name='script-fu-test-sphere-v3' if case.startswith('sphere-') else 'test-import-plug-ins' if case=='plugin-import' else 'test-export-plug-ins'
    proc=pdb.lookup_procedure(name);assert proc is not None,name+' is not registered'
    cfg=proc.create_config();cfg.set_property('run-mode',Gimp.RunMode.NONINTERACTIVE);cfg.set_property('image',image);cfg.set_core_object_array('drawables',[layer]);r['procedure']=name
    if case.startswith('sphere-'):
        settings={'adjustment':100,'adjustment-2':45.0 if case=='sphere-default' else 0.0 if case=='sphere-horizontal' else 180.0,'toggle':case=='sphere-default','option':1 if case=='sphere-vertical' else 0}
        for k,v in settings.items():cfg.set_property(k,v)
        cfg.set_property('color',Gegl.Color.new('white'));cfg.set_property('color-2',Gegl.Color.new('red'))
        Gimp.fonts_refresh();font=Gimp.Font.get_by_name('DejaVu Sans');assert font is not None,'DejaVu Sans is unavailable'
        cfg.set_property('font',font)
        r['parameters']={**settings,'background':'white','sphere-color':'red','font':'DejaVu Sans'}
    values=proc.run(cfg);r['pdb_status']=str(status(values));ok=status(values)==Gimp.PDBStatusType.SUCCESS
    if case.startswith('sphere-'):
        targets=[v for v in Gimp.get_images() if v.get_id()!=image.get_id()]
        for i,v in enumerate(targets):
            filename=out.parent/(case+('-partial' if not ok else '')+'-'+str(i)+'.png');export=pdb.lookup_procedure('file-png-export');ec=export.create_config();ec.set_property('run-mode',Gimp.RunMode.NONINTERACTIVE);ec.set_property('image',v);ec.set_property('file',Gio.File.new_for_path(str(filename)));ev=export.run(ec)
            r['images'].append({'file':str(filename),'width':v.get_width(),'height':v.get_height(),'export_status':str(status(ev)),'procedure_succeeded':ok})
        dims=(250,375) if case=='sphere-vertical' else (375,250)
        r['expected_dimensions']=dims
        ok=ok and len(r['images'])==1 and (r['images'][0]['width'],r['images'][0]['height'])==dims and filename.is_file() and status(ev)==Gimp.PDBStatusType.SUCCESS
    r['status']='PASS' if ok else 'FAIL'
except Exception as e:r.update(status='FAIL',error=str(e),traceback=traceback.format_exc())
finally:out.write_text(json.dumps(r,indent=2)+'\n');print('GIMP_ACCEPTANCE_JSON '+json.dumps(r),flush=True)
