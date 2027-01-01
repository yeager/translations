require 'yaml'
require 'json'
require 'i18n'
root = File.dirname(__FILE__)
dir = File.join(ARGV.fetch(0), 'config', 'locales')
I18n.load_path = Dir[File.join(dir, '*.{en,sv}.yml')] + %w[en sv].map { |l| File.join(dir, "#{l}.yml") }
I18n.available_locales = [:en, :sv]
I18n.backend.eager_load!
refs = JSON.parse(File.read(File.join(root, 'references.json')))
known = 0
external = []
errors = []
refs.each do |key, locations|
  en = I18n.t(key, locale: :en, resolve: false, default: nil)
  if en.nil?
    external << {key: key, locations: locations}
    next
  end
  known += 1
  sv = I18n.t(key, locale: :sv, resolve: false, default: nil)
  errors << {key: key, locations: locations} if sv.nil?
end
result = {literal_references: refs.size, present_in_english: known, missing_in_swedish: errors, absent_in_both_or_external: external}
puts JSON.pretty_generate(result)
exit(errors.empty? ? 0 : 1)
