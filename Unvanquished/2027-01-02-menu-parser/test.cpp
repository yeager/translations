#include <iostream>
#include <set>
#include <filesystem>
#include <fstream>
#include "tinygettext/dictionary_manager.hpp"
class LocalFileSystem : public tinygettext::FileSystem {
public:
  std::vector<std::string> open_directory(const std::string &path) override {
    std::vector<std::string> names;
    for (const auto &entry : std::filesystem::directory_iterator(path))
      names.push_back(entry.path().filename().string());
    return names;
  }
  std::unique_ptr<std::istream> open_file(const std::string &path) override {
    return std::make_unique<std::ifstream>(path);
  }
};
int main(int argc, char **argv) {
  tinygettext::DictionaryManager manager("UTF-8", std::make_unique<LocalFileSystem>());
  manager.add_directory(argv[1]);
  auto langs = manager.get_languages();
  bool found = false;
  auto sv = tinygettext::Language::from_env("sv");
  for (const auto &l : langs) if (l.get_language() == "sv") found = true;
  std::cout << "swedish_available=" << found << "\n";
  manager.set_language(sv);
  for (const char *key : {"Leave match", "Resume action", "Join Aliens",
       "Join Humans", "Spectate", "Democracy", "Main menu", "Server listings",
       "Start local/LAN game", "Options", "Gameplay guide", "Quit game"})
    std::cout << key << "\t" << manager.get_dictionary().translate(key) << "\n";
  return found ? 0 : 1;
}
