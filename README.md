# Currency

A simple SwiftUI currency converter for iPhone and iPad, running iOS 26 or later.

<a href="https://apps.apple.com/app/id6816213577"><img src="Website/assets/app-store-badge.svg" alt="Download on the App Store" width="144"></a>

[Website](https://currency.dimasike.com/) · [Report an issue](https://github.com/DimaMishchenko/currency/issues)

[![Tests](https://github.com/DimaMishchenko/currency/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/DimaMishchenko/currency/actions/workflows/tests.yml)

## Overview

- Convert currencies, crypto, and precious metals with your own currency list.
- Keep converting offline with saved rates.
- Explore exchange-rate history and see rates on Home and Lock Screen widgets.

![Currency onboarding, converter, and widgets on iPhone](Documentation/Screenshots/currency.png)

## Run locally

Install Xcode 27.1 or later and [mise](https://mise.jdx.dev/), then run:

```sh
mise install
mise exec -- tuist install
mise exec -- tuist generate
```

Open the `Currency` scheme and choose an iOS 26+ simulator. No Tuist account is required.

## Development

`Apps/` contains app executables and their internal modules, `AppExtensions/` contains extensions, `Features/` owns user capabilities, `Domain/` owns reusable business logic, and `Foundation/` holds DesignSystem and CoordinatedFiles.

[Development guide](Documentation/Development.md) · [Architecture](Documentation/Architecture.md) · [Decisions](Documentation/Decisions.md) · [Third-party assets](Documentation/ThirdPartyAssets.md)

## Community

[Contributing](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Security](.github/SECURITY.md) · [Support](.github/SUPPORT.md)

## Acknowledgements

[e2e](https://github.com/tester-army/e2e) powers the real-app end-to-end test suite.

## App information

[Privacy Policy](Documentation/PrivacyPolicy.md) · [Terms of Use](Documentation/TermsOfUse.md)
