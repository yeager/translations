## Summary

The vault-creation screen still says that forgotten passwords make recovery impossible, although `VaultListPresenter.onVaultCreated` displays a recovery key after creation. Update the warning to explain that a saved recovery key is required.

Also correct six English dialog values found during Swedish localization review: “basic” instead of “biometric” in the enrollment title, two `wan\'t` typos, two stray closing quotes in Hub messages, and “Trust this hosts?”.

## Related Issues

Found during localization review. No matching issue was found for the creation-warning resource key.

## Validation

- Compiled the updated English `values/strings.xml` with Android SDK 36.1.0 `aapt2 compile` (passed).
- Parsed both versions: all 700 resource keys are preserved and exactly seven English values changed.
- Checked XML attributes, links and format signatures; `git diff --check` passes.
- Reviewed the creation-screen layout and the presenter's recovery-key dialog flow.

Full Gradle builds and Android application UI tests were not run.

## Checklist

- [ ] I have run the tests locally and they pass
- [x] I have used generative AI tools to create this contribution and fully understand, reviewed, and tested the result (see [Use of Generative AI](https://github.com/cryptomator/.github/blob/main/CONTRIBUTING.md#-use-of-generative-ai))
- [x] I agree to follow the [Code of Conduct](https://github.com/cryptomator/.github/blob/main/CODE_OF_CONDUCT.md)

AI assistance: prepared with Codex. The diff was reviewed and the resource checks above passed; the full-app test checkbox is intentionally left unchecked.
