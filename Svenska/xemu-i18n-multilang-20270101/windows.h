#pragma once
#include <cwchar>
#include <cstdlib>
#include <clocale>
#include <cstddef>
#include <cstring>
using ULONG = unsigned long;
using BOOL = int;
constexpr int CP_UTF8 = 65001;
constexpr int MUI_LANGUAGE_NAME = 8;
constexpr int ERROR_INSUFFICIENT_BUFFER = 122;
constexpr int LOCALE_NAME_MAX_LENGTH = 85;
#define G_N_ELEMENTS(a) (sizeof(a)/sizeof((a)[0]))
extern const wchar_t *test_languages;
inline BOOL GetUserPreferredUILanguages(int, ULONG *count, wchar_t *out, ULONG *size) {
    auto n = std::wcslen(test_languages) + 2;
    *count = 1;
    if (!out) { *size = n; return 1; }
    if (*size < n) return 0;
    std::wmemcpy(out, test_languages, n-1); out[n-1] = 0; return 1;
}
inline unsigned long GetLastError() { return 0; }
inline int WideCharToMultiByte(int, int, const wchar_t *src, int, char *out, int size, void *, void *) {
    auto n = std::wcstombs(nullptr, src, 0);
    if (n == static_cast<size_t>(-1)) return 0;
    if (!out) return n+1;
    if (size < static_cast<int>(n+1)) return 0;
    std::wcstombs(out, src, size); return n+1;
}
inline int GetUserDefaultLocaleName(wchar_t *, size_t) { return 0; }
