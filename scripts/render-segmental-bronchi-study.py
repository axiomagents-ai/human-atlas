"""Local SVG raster inspection via librsvg/cairo, not browser rendering."""
import ctypes as C
from pathlib import Path
r=C.CDLL('librsvg-2.so.2');c=C.CDLL('libcairo.so.2');g=C.CDLL('libgobject-2.0.so.0')
r.rsvg_handle_new_from_file.argtypes=[C.c_char_p,C.c_void_p];r.rsvg_handle_new_from_file.restype=C.c_void_p
c.cairo_image_surface_create.argtypes=[C.c_int,C.c_int,C.c_int];c.cairo_image_surface_create.restype=C.c_void_p
c.cairo_create.argtypes=[C.c_void_p];c.cairo_create.restype=C.c_void_p
r.rsvg_handle_render_cairo.argtypes=[C.c_void_p,C.c_void_p];r.rsvg_handle_render_cairo.restype=C.c_int
c.cairo_surface_write_to_png.argtypes=[C.c_void_p,C.c_char_p];c.cairo_destroy.argtypes=[C.c_void_p];c.cairo_surface_destroy.argtypes=[C.c_void_p];g.g_object_unref.argtypes=[C.c_void_p]
for stage in ['inventory','names','scales']:
 source=Path('offline/app/segmental-bronchi-study-'+stage+'.svg').resolve();target=Path('docs/qa/segmental-bronchi-study-'+stage+'.png').resolve();err=C.c_void_p();h=r.rsvg_handle_new_from_file(str(source).encode(),C.byref(err));assert h,(source,C.cast(err,C.POINTER(C.c_void_p))[2] if err.value else None)
 surface=c.cairo_image_surface_create(0,900,600);ctx=c.cairo_create(surface);assert r.rsvg_handle_render_cairo(h,ctx);assert c.cairo_surface_write_to_png(surface,str(target).encode())==0;c.cairo_destroy(ctx);c.cairo_surface_destroy(surface);g.g_object_unref(h)
