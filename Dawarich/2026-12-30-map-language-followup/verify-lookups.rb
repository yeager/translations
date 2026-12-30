require 'yaml'
require 'i18n'
require 'json'
dir=File.join(ARGV.fetch(0),'config','locales')
files=Dir[File.join(dir,'*.sv.yml')]+[File.join(dir,'sv.yml')]
I18n.load_path=files
I18n.available_locales=[:sv]
I18n.backend.eager_load!
checked=0
errors=[]
walk=lambda do |v,p|
 case v
 when Hash
  v.each { |k,x| walk.call(x,p+[k.to_s]) }
 when Array
  # Array entries are accessed as a whole by Rails.
 when String
  next if p.first=='javascript'
  checked+=1
  begin
   vars=v.scan(/%\{([^}]+)\}/).flatten.to_h { |n| [n.to_sym,n=='count' ? 2 : 'test'] }
   result=I18n.t(p.join('.'),locale: :sv,raise:true,resolve:false,**vars)
   expected=vars.empty? ? v : I18n.interpolate(v,vars)
   errors << {key:p.join('.'),type:'different'} unless result==expected
  rescue => e
   errors << {key:p.join('.'),type:e.class.name,message:e.message[0,180]}
  end
 end
end
files.each { |f| walk.call(YAML.load_file(f).fetch('sv'),[]) }
puts JSON.pretty_generate(checked:checked,errors:errors)
exit(errors.empty? ? 0 : 1)
