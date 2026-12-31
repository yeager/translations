require 'i18n'
require 'yaml'
require 'json'
dir = File.join(ARGV.fetch(0), 'config', 'locales')
I18n.load_path = [File.join(dir, 'en.yml'), File.join(dir, 'sv.yml')]
I18n.available_locales = [:en, :sv]
expected = {
  en: ['User registration has been enabled.', 'User registration has been disabled.'],
  sv: ['Användarregistreringen har aktiverats.', 'Användarregistreringen har inaktiverats.']
}
results = {}
expected.each do |locale, messages|
  I18n.with_locale(locale) do
    [true, false].each_with_index do |enabled, i|
      status = I18n.t(enabled ? 'controllers.settings.users.registration_status_enabled' : 'controllers.settings.users.registration_status_disabled')
      message = I18n.t('controllers.settings.users.user_registration_has_been_status', status: status)
      raise "Unexpected #{locale} result" unless message == messages[i]
      results["#{locale}-#{enabled}"] = message
    end
  end
end
puts JSON.pretty_generate(results)
