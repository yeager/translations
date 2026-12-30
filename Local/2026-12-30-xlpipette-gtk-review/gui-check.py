import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1])/'usr/lib/xl-pipette'))
import gi
gi.require_version('Gtk','3.0')
from gi.repository import Gtk,GLib,Gio
import i18n,config,window
class App(Gtk.Application):
 def __init__(self):
  super().__init__(application_id='org.example.XlPipetteReview',flags=Gio.ApplicationFlags.NON_UNIQUE)
  self.result=None
 def do_activate(self):
  settings=config.load_settings();settings['tips']=False
  self.win=window.PipetteWindow(self,settings)
  self.win.present()
  GLib.timeout_add(800,self.inspect)
 def inspect(self):
  values=[]
  def walk(w):
   if isinstance(w,Gtk.Label):values.append(w.get_text())
   if isinstance(w,Gtk.Button) and w.get_label():values.append(w.get_label())
   if isinstance(w,Gtk.Container):
    for child in w.get_children():walk(child)
  walk(self.win)
  expected=['Kontrast','Bakgrund','Färg','Palett','Stäng']
  self.result={'expected':expected,'found':[s for s in expected if s in values],'widget_text_count':len(values)}
  self.win.destroy();self.quit();return False
app=App();code=app.run([sys.argv[0]])
print(json.dumps(app.result,ensure_ascii=False,indent=2))
if code or not app.result or app.result['found']!=app.result['expected']:sys.exit(1)
