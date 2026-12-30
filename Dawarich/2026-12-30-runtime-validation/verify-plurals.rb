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
 next unless v.is_a?(Hash)
 if v.key?('one') && v.key?('other') && v.values.all? { |x| x.is_a?(String) }
  next if p.first=='javascript'
  values=v.values.join(' ')
  vars=values.scan(/%\{([^}]+)\}/).flatten.uniq.reject { |n| n=='count' }.to_h { |n| [n.to_sym,'test'] }
  [0,1,2,1000].each do |count|
   begin
    result=I18n.t(p.join('.'),locale: :sv,count: count,raise: true,**vars)
    raise 'Not a string' unless result.is_a?(String)
    form=count==0 && v.key?('zero') ? 'zero' : count==1 ? 'one' : 'other'
    template=v.fetch(form)
    expected=I18n.interpolate(template,vars.merge(count: count))
    raise 'Unexpected plural form' unless result==expected
    checked+=1
   rescue => e
    errors << {key:p.join('.'),count:count,error:e.class.name,message:e.message[0,180]}
   end
  end
 else
  v.each { |k,x| walk.call(x,p+[k.to_s]) }
 end
end
files.each { |f| walk.call(YAML.load_file(f).fetch('sv'),[]) }
puts JSON.pretty_generate(checked:checked,errors:errors)
exit(errors.empty? ? 0 : 1)
