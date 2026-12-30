# Run with Ruby, Psych and i18n 1.15.2 (the version in Gemfile.lock).
require 'yaml'
require 'i18n'
require 'json'
dir = File.join(ARGV.fetch(0), 'config', 'locales')
files = Dir[File.join(dir, '*.sv.yml')] + [File.join(dir, 'sv.yml')]
I18n.load_path = files
I18n.available_locales = [:sv]
I18n.backend.eager_load!
count = 0
errors = []
walk = lambda do |value, path|
  case value
  when Hash
    value.each { |key, child| walk.call(child, path + [key.to_s]) }
  when Array
    value.each_with_index { |child, index| walk.call(child, path + [index.to_s]) }
  when String
    count += 1
    begin
      # JavaScript strings use the frontend interpolator.
      next if path.first == 'javascript'
      vars = value.scan(/%\{([^}]+)\}/).flatten.to_h { |name| [name.to_sym, name == 'count' ? 2 : 'test'] }
      I18n.interpolate(value, vars) unless vars.empty?
    rescue StandardError => e
      errors << {key: path.join('.'), error: e.class.name, message: e.message}
    end
  end
end
files.each do |file|
  data = YAML.load_file(file).fetch('sv')
  walk.call(data, [])
end
I18n.load_path += [File.join(dir, 'en.yml')]
I18n.available_locales = [:en, :sv]
I18n.backend.reload!
format_checks = {}
[:en, :sv].each do |locale|
  begin
    result = I18n.t('services.exports.create.unsupported_file_format', locale: locale,
                    file_format: 'zip', raise: true)
    raise 'Missing interpolated value' unless result.include?('zip')
    format_checks[locale] = result
  rescue StandardError => e
    errors << {key: locale.to_s, error: e.class.name, message: e.message}
  end
end
puts JSON.pretty_generate(ruby: RUBY_VERSION, psych: Psych::VERSION, i18n: I18n::VERSION,
                          files: files.size, strings: count, interpolation_errors: errors,
                          format_checks: format_checks)
exit(errors.empty? ? 0 : 1)
