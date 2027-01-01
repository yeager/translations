require 'yaml'
require 'i18n'
dir = File.join(ARGV.fetch(0), 'config', 'locales')
I18n.load_path = Dir[File.join(dir, '*.{en,sv}.yml')] + %w[en sv].map { |l| File.join(dir, "#{l}.yml") }
I18n.available_locales = [:en, :sv]
{en: 'Places', sv: 'Platser'}.each do |locale, expected|
  actual = I18n.t('places.index.places', locale: locale, raise: true)
  raise "#{locale}: #{actual}" unless actual == expected
  puts "#{locale}: #{actual}"
end
view = File.read(File.join(ARGV.fetch(0), 'app/views/achievements/collectibles/index.html.erb'))
raise 'Missing translated link' unless view.include?("link_to t('places.index.places'), places_path")
