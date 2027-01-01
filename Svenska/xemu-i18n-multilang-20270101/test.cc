#include "i18n.hh"
#include "messages.hh"
#include "expected.hh"
#include "menu-messages.hh"
#include <cassert>
#include <chrono>
#include <clocale>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
const wchar_t *test_languages;
static volatile uintptr_t sink;
__attribute__((noinline)) static const char *source_text(const char *s) { return s; }
int main(int argc, char **argv) {
    assert(argc == 2);
    std::setlocale(LC_ALL, "C.UTF-8");
    wchar_t locale[100];
    assert(std::mbstowcs(locale, argv[1], 100) != static_cast<size_t>(-1));
    test_languages = locale;
    xemu_i18n_select_catalog();
    static_assert(sizeof(messages) == sizeof(swedish));
    size_t count = sizeof(messages)/sizeof(messages[0]);
    for (size_t i=0; i<count; ++i) {
        const char *actual = xemu_i18n_gettext(messages[i]);
        std::string expected = std::strcmp(argv[1], "sv-SE") == 0 ? swedish[i] :
            std::strcmp(argv[1], "zz") == 0 ? std::string("[ZZ] ") + messages[i] : messages[i];
        if (std::strcmp(actual, expected.c_str())) {
            std::fprintf(stderr, "Mismatch at %zu: %s\n", i, messages[i]); return 1;
        }
    }
    assert(std::strcmp(xemu_i18n_gettext("unknown"), "unknown") == 0);
    using Fn = const char *(*)(const char *);
    auto bench = [&](Fn fn) {
        auto start=std::chrono::steady_clock::now();
        uintptr_t sum=0;
        for (int repeat=0; repeat<30000; ++repeat)
            for (const char *message : menu_messages)
                sum += reinterpret_cast<uintptr_t>(fn(message)) & 255;
        sink=sum;
        return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now()-start).count();
    };
    double before=bench(source_text), after=bench(xemu_i18n_gettext);
    std::printf("%s: %zu lookups verified; %.0f calls, source %.2f ms, catalog %.2f ms\n",
                argv[1], count, sizeof(menu_messages)/sizeof(menu_messages[0])*30000.0, before, after);
}
