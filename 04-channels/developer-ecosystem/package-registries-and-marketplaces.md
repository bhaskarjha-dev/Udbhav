# Package Registries and Marketplaces

> **Phase:** P1–P4 · **Outcomes:** O2, O9, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- Registries and marketplaces are Conversion and durable-discoverability channels, not Reach channels. They turn attention you earned elsewhere into a one-line install and then compound for years; a listing with no outside demand gets almost no installs (heuristic).
- On or before T0, publish everything that is instant and unreviewed: the language registry of each audience you serve, GitHub Releases with binaries, a container image, your own Homebrew tap and Scoop bucket, and (for AI tools) the official MCP Registry. All of these are free.
- Start gated stores weeks ahead, because review time is the constraint you cannot buy down: Slack's functional review "takes up to 10 weeks", Atlassian approvals take 10–15 business days, Google Play makes new personal accounts run a 14-day closed test with 12 testers, and Chrome review "can take up to a few weeks" (sources in the tables below).
- Curated repositories want traction first: Homebrew core asks for 75 stars (225 if you submit your own project), Scoop's Main bucket for 500 stars and 150 forks, Debian for a sponsor. Ship your own tap, bucket or repo on day one and graduate later.
- Long-lived publish tokens are on the way out. npm removed legacy tokens in November 2025, the VS Code Marketplace retires Azure DevOps personal access tokens on 1 December 2026, and n8n only verifies nodes published with provenance. Set up trusted publishing (OIDC from CI) plus attestations once; it is now a visible trust signal.
- The AI row changed most in 2026: OpenAI is retiring custom GPTs (standard retirement scheduled for 11 December 2026) in favour of a plugin directory shared by ChatGPT and Codex, Anthropic takes plugins and connectors through one developer portal, and the official MCP Registry is still labelled preview.
- Check your name on every target before you announce. Placeholder packages violate npm, PyPI and crates.io policy, so claim names by publishing something real.

## Scorecard

*Editorial judgment*, not measurement. Allocator numbers refer to the seven attention allocators in [STRUCTURE.md](../../STRUCTURE.md).

| Family | Allocators served | Class | Spike or compounding | Impact (1–5) | Effort (1–5) | Cost | Time to result | Best for | Poor fit |
|---|---|---|---|---|---|---|---|---|---|
| Language registries | Platforms (6), AI agents (7), ranking (1) | Borrowed, Embedded | Compounding | 5 | 1 | Free | Minutes to list, months to compound | Libraries, SDKs, CLIs | Non-developer products |
| OS package managers | Platforms (6), human gatekeepers (2) | Borrowed | Compounding | 4 | 2 (own tap) to 4 (core repos) | Free | Minutes (own) to months (distro) | CLIs, desktop apps | Libraries, SaaS |
| Containers, infrastructure, CI | Platforms (6), ranking (1) | Borrowed, Embedded | Compounding | 4 | 2 | Free | Minutes | Servers, operators, CI tools | Consumer apps |
| Editor and browser stores | Platforms (6), ranking (1), gatekeepers (2) | Borrowed | Compounding, small spikes when featured | 4 | 3 | Free to US$99 a year | Hours to weeks | Extensions | Back-end libraries |
| App stores | Ranking (1), gatekeepers (2), platforms (6) | Borrowed | Both | 5 for mobile | 4 | US$25 once to US$99 a year, plus commissions | Days to weeks | Consumer and prosumer apps | Developer CLIs |
| SaaS ecosystems | Platforms (6), gatekeepers (2) | Borrowed | Compounding | 4 when the host is your users' daily tool | 4 | Mostly free; revenue share on paid apps | 1–10 weeks | Integrations and add-ons | Tools with no host workflow |
| Cloud marketplaces | Platforms (6), paid placement (5) | Borrowed | Compounding | 3 (5 for enterprise sales) | 5 | About 3% of transactions | Weeks to months | B2B with enterprise buyers | Free OSS, Tier S |
| AI ecosystems | AI agents (7), platforms (6) | Borrowed, Embedded | Compounding but unstable | 4 for AI-native tools | 2–4 | Free to a paid plan | Minutes to an unstated review time | Models, MCP servers, agent plugins | Products with no agent use case |

## How it really works

Everything below is "as of Nov 2026" and was checked against the linked primary pages on 2026-11-28 unless marked otherwise. Fees and review times change; re-check the linked page before you commit a date.

**Three kinds of gate decide your schedule.**

1. *Open and instant*: language registries, GitHub Releases, GHCR, Docker Hub, your own tap or bucket, the AUR, Open VSX, GitHub Marketplace actions, Hugging Face, the MCP Registry. Nobody reviews; the only risks are name collisions and irreversible mistakes.
2. *Automated checks plus light review*: winget, Chocolatey, Snap, Firefox, Edge, JetBrains, Zapier, Obsidian. Expect hours to a few weeks.
3. *Curated or commercial*: Homebrew core, Scoop Main, nixpkgs, Debian and Fedora, Flathub, app stores, Slack, Shopify, Atlassian, cloud marketplaces, the Claude and OpenAI directories. Expect notability thresholds, identity verification, policy review and at least one round of requested changes.

**What a listing buys.** It puts you on the default install path of an ecosystem (lower time-to-first-value), lends you the platform's trust signals (badges, provenance, review), and makes you findable by registry search, web search and coding agents that read registry metadata before choosing a tool (inference; see [ai-and-llm-discovery.md](ai-and-llm-discovery.md)). It does not create demand: ranking inside stores follows usage. Chrome ranks with "a heuristic that takes into account ratings from users as well as usage statistics, such as the number of downloads vs. uninstalls over time" ([Chrome Web Store](https://developer.chrome.com/docs/webstore/discovery)), and Anthropic says directory "ranking is usage-based, similar to other app stores" ([Claude docs](https://claude.com/docs/connectors/directory.md)).

**Unwritten rule (heuristic).** Reviewers and packagers are volunteers or small teams. A clean, policy-compliant submission from an upstream that answers within a day gets merged; arguing about notability does not.

### Matrix: product type to publish targets

| Product type | Publish on day one (instant, free) | Submit after traction (curated) | Start early (review or prerequisites) |
|---|---|---|---|
| CLI or developer tool (compiled binary) | GitHub Releases with per-platform binaries; own Homebrew tap; own Scoop bucket; crates.io, npm or PyPI package for the ecosystems your users live in; GHCR and Docker Hub image; AUR `-bin` package | homebrew-core, nixpkgs, Scoop Main or Extras, winget, Chocolatey, Debian, Fedora | macOS Developer ID and notarization; Windows code signing |
| Library or SDK | The registry of each language: npm or JSR, PyPI, crates.io, Go proxy, Maven Central, NuGet, RubyGems, Packagist, Hex, pub.dev | conda-forge, distro packages | Maven namespace verification; pub.dev verified publisher |
| Self-hosted server or service | GHCR and Docker Hub image; Helm chart on Artifact Hub; `.deb` and `.rpm` on Releases | Docker-Sponsored Open Source, distro repositories | Cloud marketplaces (Tier M–L) |
| Infrastructure as code | Terraform Registry provider or module; OpenTofu Registry | — | — |
| CI integration | GitHub Marketplace action; GitLab CI/CD Catalog component | — | Paid GitHub Marketplace app (needs 100 installations) |
| Editor extension | VS Code Marketplace and Open VSX | — | JetBrains Marketplace (manual review); VS Code verified publisher (6 months) |
| Browser extension | Firefox Add-ons; Microsoft Edge Add-ons | — | Chrome Web Store; Safari through the App Store |
| Desktop app | GitHub Releases; cask in your own tap; Microsoft Store; winget | homebrew-cask, Flathub (graphical apps only), Snap | Signing and notarization |
| Mobile app | F-Droid (free software only) | — | App Store; Google Play (closed test first) |
| SaaS with integrations | Zapier private integration; your own docs | — | Slack, Notion, Shopify, Atlassian, Figma, Raycast, Obsidian listings |
| B2B software sold to enterprises | — | — | AWS, Microsoft and Google Cloud marketplaces |
| Model, dataset or demo | Hugging Face repository with model card; Ollama namespace | — | — |
| MCP server, agent tool or plugin | npm, PyPI or OCI package plus the official MCP Registry; Gemini CLI extension topic; your own Claude Code marketplace | Docker MCP Catalog; Cline MCP Marketplace | Claude directory; OpenAI plugin directory |
| Automation connector | n8n community node on npm | n8n verified node | Zapier public integration; Make app review |

Games (Steam, itch.io, console stores) are covered in [10-games.md](../../09-scenarios/10-games.md); launch directories such as Product Hunt alternatives are in [launch-directories-and-listing-sites.md](../launch-platforms/launch-directories-and-listing-sites.md).

### Language registries

All are free and unreviewed. The constraint is irreversibility, so rehearse with a dry run and a pre-release version.

| Registry | Publish in one line | Rules and gotchas | Discovery surface |
|---|---|---|---|
| [npm](https://www.npmjs.com/) | `npm publish` (scoped packages: `npm publish --access public`). In CI use [trusted publishing](https://docs.npmjs.com/trusted-publishers): OIDC from GitHub Actions (GitHub-hosted runners), GitLab.com shared runners or CircleCI cloud; needs npm CLI 11.5.1+ and Node 22.14.0+. | Only granular tokens exist since November 2025 ([access tokens](https://docs.npmjs.com/about-access-tokens)). You can unpublish a new package only within 72 hours and only if nothing depends on it ([unpublish policy](https://docs.npmjs.com/policies/unpublish)). Optional [staged publishing](https://docs.npmjs.com/staged-publishing) adds a 2FA approval before a version goes live. | npmjs.com search; the README is the listing page; trusted publishing generates provenance automatically ([GitHub changelog](https://github.blog/changelog/2025-07-31-npm-trusted-publishing-with-oidc-is-generally-available/)). |
| [JSR](https://jsr.io/) | `npx jsr publish` or `deno publish`; run with `--dry-run` first ([docs source](https://github.com/jsr-io/jsr/blob/main/frontend/docs/publishing-packages.md)). | jsr.io refused our automated fetch, so these details come from the docs source in the JSR repository. | The [JSR score](https://github.com/jsr-io/jsr/blob/main/frontend/docs/scoring.md) (0–100%) ranks search results: documentation, no slow types, provenance, a description, runtime compatibility. |
| [PyPI](https://pypi.org/) | `uv build && uv publish` ([uv guide](https://docs.astral.sh/uv/guides/package/)) or `python -m build && twine upload dist/*`. In CI use a [Trusted Publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/): GitHub Actions, GitLab CI/CD, Google Cloud or ActiveState. | A name is refused when it is "too similar to an existing project" ([naming rules](https://docs.pypi.org/project-management/choosing-a-name/)). A pending publisher "does not create a project or reserve a project's name until it is actually used to publish" ([PyPI docs](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)). | The project page renders your README; PyPI stores [attestations](https://docs.pypi.org/attestations/) (PEP 740). |
| [crates.io](https://crates.io/) | `cargo login`, `cargo publish --dry-run`, `cargo publish` ([Cargo book](https://doc.rust-lang.org/cargo/reference/publishing.html)). Trusted publishing covers GitHub Actions and GitLab.com ([January 2026 update](https://blog.rust-lang.org/2026/01/21/crates-io-development-update/)); the first release is manual ([July 2025 update](https://blog.rust-lang.org/2025/07/11/crates-io-development-update-2025-07/)). | "A publish is generally permanent"; the `.crate` file is limited to 10 MB ([Cargo book](https://doc.rust-lang.org/cargo/reference/publishing.html)). | crates.io search, keywords and categories; docs.rs builds your API docs. |
| [Go modules](https://go.dev/doc/modules/publishing) | `git tag v0.1.0 && git push origin v0.1.0`, then `GOPROXY=proxy.golang.org go list -m example.com/mod@v0.1.0`. | No account, no upload. "Don't change a tagged version of a module after publishing it." | [pkg.go.dev](https://pkg.go.dev/about) indexes from the module proxy; press "Request" on your package URL if it is missing. |
| [Maven Central](https://central.sonatype.com/) | Verify a namespace (DNS TXT record, or automatic `io.github.<username>`), then upload through the Central Portal with a Maven or Gradle plugin ([namespace](https://central.sonatype.org/register/namespace/), [portal guide](https://central.sonatype.org/publish/publish-portal-guide/)). | Validation "should not take more than a few minutes". Every artifact needs sources and Javadoc JARs, checksums, GPG signatures and full POM metadata ([requirements](https://central.sonatype.org/publish/requirements/)). OSSRH was shut down on 30 June 2025 ([notice](https://central.sonatype.org/pages/ossrh-eol/)), so older tutorials are wrong. | central.sonatype.com search. |
| [NuGet](https://www.nuget.org/) | `dotnet nuget push pkg.nupkg --api-key <key> --source https://api.nuget.org/v3/index.json` ([docs](https://learn.microsoft.com/en-us/nuget/nuget-org/publish-a-package)). In CI use [Trusted Publishing](https://learn.microsoft.com/en-us/nuget/nuget-org/trusted-publishing) from GitHub Actions or GitLab; the temporary key is valid for 1 hour. | If the package ID already exists you get an error and must rename. | [Reserve your ID prefix](https://learn.microsoft.com/en-us/nuget/nuget-org/id-prefix-reservation) to get the visual indicator on nuget.org and in Visual Studio. |
| [RubyGems](https://rubygems.org/) | `gem build x.gemspec && gem push x-0.1.0.gem` ([guide](https://guides.rubygems.org/publishing/)); in CI use [trusted publishing](https://guides.rubygems.org/trusted-publishing/) from GitHub Actions. | The gem name must be unique. | rubygems.org search. |
| [Packagist](https://packagist.org/) | Sign in and submit your public repository URL ([about](https://packagist.org/about)). | The `vendor/project` name "can not change". | packagist.org search. |
| [Hex](https://hex.pm/) | `mix hex.user register`, then `mix hex.publish` ([docs](https://hex.pm/docs/publish)). | Semantic versioning and SPDX licence identifiers are required. | hex.pm search; docs are published automatically to hexdocs.pm. |
| [pub.dev](https://pub.dev/) | `dart pub publish --dry-run`, then `dart pub publish`; needs a Google Account ([docs](https://dart.dev/tools/pub/publishing)). | "Publishing is forever." | Search shows likes, pub points and downloads ([scoring](https://pub.dev/help/scoring)); a verified publisher (domain) gets a badge. |
| [conda-forge](https://conda-forge.org/) | Pull request with a recipe to `conda-forge/staged-recipes` (generate it with grayskull); on merge you get a feedstock ([docs](https://conda-forge.org/docs/maintainer/adding_pkgs/)). | Human review by volunteers; no service level stated (unverified). | The conda-forge channel. |

### OS package managers

| Target | Publish in one line | Review, cost and criteria | Discovery surface |
|---|---|---|---|
| Homebrew, your own tap | `brew tap-new you/homebrew-tap`, add the formula, push to `github.com/you/homebrew-tap`; users run `brew install you/tap/flakehound` ([tap guide](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap)). | Free, instant, no review. "Distribution through a third-party tap does not imply Homebrew endorsement or support" ([policy](https://docs.brew.sh/Package-Acceptance-Policy)). You may ship prebuilt binaries. | None; you bring the traffic. |
| [homebrew-core](https://docs.brew.sh/Acceptable-Formulae) | `brew create URL`, write a test, open a pull request ([guide](https://docs.brew.sh/Adding-Software-to-Homebrew)). | Maintainer review. Must be open source under a DFSG-compatible licence, build from source, have a stable tagged release and a working livecheck. Notability: at least 30 forks, 30 watchers or 75 stars; for a self-submission by the repository owner, 90 forks, 90 watchers or 225 stars ([policy](https://docs.brew.sh/Package-Acceptance-Policy)). | `brew search`, formulae.brew.sh, default `brew install name`. |
| [homebrew-cask](https://docs.brew.sh/Acceptable-Casks) | `brew create --cask URL`, pull request. | For graphical or binary-only software. Same notability policy; artefacts "must pass Homebrew's Gatekeeper checks", so sign and notarize. | As above. |
| apt (`.deb`) | Day one: attach a `.deb` to GitHub Releases or host your own apt repository. Official Debian: file an Intent To Package bug ([WNPP](https://www.debian.org/devel/wnpp/)), package it, find a sponsor ([Debian Mentors](https://mentors.debian.net/intro-maintainers/)). | Own repository: free and instant. Debian: slow and sponsor-dependent; "Please do not treat Debian as a platform to advertise your own software, unless there is some real request for it." | Debian and Ubuntu archives, long term. |
| rpm and [COPR](https://copr.fedorainfracloud.org/) | Day one: `.rpm` on Releases. COPR builds a repository from your source RPM; users run `dnf copr enable you/project`. Official Fedora: package review plus sponsorship into the packager group ([process](https://docs.fedoraproject.org/en-US/package-maintainers/New_Package_Process_for_New_Contributors/)). | COPR: free with a Fedora account, no review. Fedora: review and sponsor. | Fedora repositories, long term. |
| [AUR](https://wiki.archlinux.org/title/AUR_submission_guidelines) | `git clone ssh://aur@aur.archlinux.org/flakehound-bin.git`, add `PKGBUILD` and `.SRCINFO`, `git push`. | Free, instant, unvetted. Must not duplicate a package in the official repositories and must be useful to more than a few people. | AUR search and votes. |
| [nixpkgs](https://github.com/NixOS/nixpkgs/blob/master/pkgs/README.md) | Pull request adding `pkgs/by-name/fl/flakehound/package.nix`; or ship a `flake.nix` in your own repository today. | Committer review, no service level. The package must be "ready for general use" and you should be willing to maintain it for at least one release cycle. | search.nixos.org (unverified), `nix run nixpkgs#name`. |
| Scoop | Own bucket (a git repository of JSON manifests) today. Later: pull request to Main or [Extras](https://github.com/ScoopInstaller/Extras). | [Main criteria](https://github.com/ScoopInstaller/Scoop/wiki/Criteria-for-including-apps-in-the-main-bucket): "a reasonably well-known and widely used developer tool (e.g. if it's a GitHub project, it should have at least 500 stars and 150 forks)", latest stable, full version. Extras takes manifests that do not fit Main. | scoop.sh search. |
| [winget](https://learn.microsoft.com/en-us/windows/package-manager/package/) | `winget install wingetcreate`, `wingetcreate new`, accept the prompt to open a pull request to `microsoft/winget-pkgs` ([manifest guide](https://learn.microsoft.com/en-us/windows/package-manager/package/manifest)). | Free. Automated validation; "Manifests may also be reviewed manually"; "Microsoft reserves the right to refuse a submission for any reason" ([repository docs](https://learn.microsoft.com/en-us/windows/package-manager/package/repository)). | `winget search`, preinstalled on current Windows. |
| [Chocolatey](https://docs.chocolatey.org/en-us/community-repository/moderation/) | `choco pack`, then `choco push` to the community repository. | Free. "All new versions of packages are human reviewed prior to approval" unless the package is trusted; validator, verifier and scanner run first. No time is promised. | community.chocolatey.org. |
| [Snap](https://documentation.ubuntu.com/snapcraft/stable/how-to/publishing/publish-a-snap/) | `snapcraft register name`, then `snapcraft upload --release=stable name.snap`. | Free. Automated review; "If no errors are found, the store makes the snap immediately available". CLI tools that need classic confinement are flagged for human review and the publisher is vetted ([process](https://forum.snapcraft.io/t/process-for-reviewing-classic-confinement-snaps/1460)). | Snap Store. |
| [Flathub](https://docs.flathub.org/docs/for-app-authors/submission) | Pull request against the `new-pr` branch of `flathub/flathub`. | Free. Volunteer reviewers, "no definite time limit". "Console softwares will not be accepted" ([requirements](https://docs.flathub.org/docs/for-app-authors/requirements)), so this is for graphical apps only. | Flathub store; a verified badge after you prove domain ownership ([verification](https://docs.flathub.org/docs/for-app-authors/verification)). |

Track which distributions already package you, and which are out of date, on [Repology](https://repology.org/docs/about), which "tracks and compares package versions in more than 120 package repositories".

### Containers, infrastructure and CI

| Target | Publish in one line | Review, cost and limits | Discovery surface |
|---|---|---|---|
| [Docker Hub](https://hub.docker.com/) | `docker buildx build --push -t you/flakehound:1.0.0 .` | Free public repositories. Your users hit pull limits: 100 pulls per 6 hours unauthenticated, 200 on a Personal account ([usage](https://docs.docker.com/docker-hub/usage/)). The [Docker-Sponsored Open Source programme](https://docs.docker.com/docker-hub/repos/manage/trusted-content/dsos-program/) removes limits for non-commercial projects and adds a badge, renewable yearly. [Verified Publisher](https://docs.docker.com/docker-hub/repos/manage/trusted-content/dvp-program/) is a paid programme. [Official Images](https://docs.docker.com/docker-hub/repos/manage/trusted-content/official-images/) start as pull requests to `docker-library/official-images`. | Hub search and trust badges. |
| [GHCR](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) | `docker push ghcr.io/OWNER/IMAGE:TAG` (use `GITHUB_TOKEN` in Actions). | "GitHub Packages usage is free for public packages" ([billing](https://docs.github.com/en/billing/concepts/product-billing/github-packages)). Gotcha: "When you first publish a package, the default visibility is private"; switch it to public or nobody can pull. | Packages panel on the repository; public images pull anonymously. |
| [Artifact Hub](https://artifacthub.io/docs/topics/repositories/) | Sign in, open the control panel, add your Helm, OCI or plugin repository. | Free, indexed automatically. "Verified publisher" comes from an `artifacthub-repo.yml` file containing your repository ID; "Official" status is requested separately. | artifacthub.io search. |
| Terraform Registry | Provider: public GitHub repository named `terraform-provider-{NAME}`, GPG-signed release, sign in with GitHub and publish ([providers](https://developer.hashicorp.com/terraform/registry/providers/publishing)). Module: repository named `terraform-<PROVIDER>-<NAME>` with `x.y.z` tags ([modules](https://developer.hashicorp.com/terraform/registry/modules/publish)). | Free, automated; "publishing a module takes only a few minutes". | registry.terraform.io search. |
| [OpenTofu Registry](https://github.com/opentofu/registry) | Open an issue from the provider, module or signing-key template. | Free. | registry.opentofu.org. |
| GitHub Marketplace, actions | Repository with a single root `action.yml`; draft a release and tick "Publish this Action to the GitHub Marketplace" (2FA required) ([docs](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace)). | Free. "Actions are published to GitHub Marketplace immediately and aren't reviewed by GitHub" if the name is unique and the repository is public. | Marketplace search and categories. The verified-creator badge is for partner organisations only. |
| GitHub Marketplace, apps | Create a listing and submit it ([overview](https://docs.github.com/en/apps/github-marketplace/github-marketplace-overview/about-github-marketplace-for-apps)). | Free plans need only the general listing requirements. Paid plans need a verified publisher organisation and "a minimum of 100 installations" for GitHub Apps or 200 users for OAuth apps ([requirements](https://docs.github.com/en/apps/github-marketplace/creating-apps-for-github-marketplace/requirements-for-listing-an-app)). | Marketplace badge. |
| [GitLab CI/CD Catalog](https://docs.gitlab.com/ci/components/) | Turn on the "CI/CD Catalog project" toggle and publish a release. | Free, no review. | Catalog listing with a 30-day usage count. |

CircleCI orbs have their own registry at circleci.com/developer/orbs; it was not verified for this file.

### Editor and IDE marketplaces

| Target | Publish in one line | Review, cost and rules | Discovery surface |
|---|---|---|---|
| [VS Code Marketplace](https://code.visualstudio.com/api/working-with-extensions/publishing-extension) | Create a publisher, then `vsce publish`. In CI use trusted publishing (`npx @vscode/vsce publish --oidc` from GitHub Actions) or Microsoft Entra ID. | Free. "On December 1, 2026, global Personal Access Tokens (PATs) in Azure DevOps are retired", so token-based pipelines break next week. Icons may not be SVG. | Search uses display name, description, categories and up to 30 keywords ([manifest](https://code.visualstudio.com/api/references/extension-manifest)). The verified-publisher badge needs an extension live for 6 months, a domain registered for 6 months and a DNS TXT record; the review answers "within 5 business days". |
| [Open VSX](https://github.com/eclipse-openvsx/openvsx/wiki/Publishing-Extensions) | Create an Eclipse account, sign the Publisher Agreement, generate a token, then `npx ovsx create-namespace <name> -p <token>` and `npx ovsx publish -p <token>`. | Free. Run by the Eclipse Foundation as a vendor-neutral alternative to Microsoft's marketplace. | open-vsx.org, used by VS Code-compatible editors that do not use Microsoft's marketplace (which ones: unverified). |
| [JetBrains Marketplace](https://plugins.jetbrains.com/docs/marketplace/uploading-a-new-plugin.html) | Create a vendor profile and upload the plugin (maximum 400 MB). | Free to list. "We manually review each Plugin and Plugin update one-by-one"; no time is guaranteed; write to them if you have heard nothing "within the next 3–4 working days" ([approval guidelines v1.3](https://plugins.jetbrains.com/docs/marketplace/jetbrains-marketplace-approval-guidelines.html)). Names are limited to 30 characters and cannot contain "Plugin", "IntelliJ" or "JetBrains". | Tags act as search filters. |
| [Zed](https://github.com/zed-industries/extensions) | Submit to `zed-industries/extensions` following the publishing guidelines. | "Every submission is reviewed, and not all of them make the cut"; unique ID and an allowed licence required ([prerequisites](https://zed.dev/docs/extensions/publishing/prerequisites)). | Extensions page inside Zed. |

### Browser extension stores

| Target | Publish in one line | Review and cost | Discovery and featuring |
|---|---|---|---|
| [Chrome Web Store](https://developer.chrome.com/docs/webstore/register) | Register, upload the ZIP in the developer dashboard, submit. | "One-time registration fee"; the page does not state the amount (US$5 is widely reported; unverified). "For most extensions, review is completed within a few days, but it can take up to a few weeks"; contact support after three weeks ([review process](https://developer.chrome.com/docs/webstore/review-process)). | Ranking uses ratings and usage. The Featured badge cannot be bought; a nomination option is being trialled through One Stop Support. The Established Publisher badge is automatic after identity verification and "at least a few months" of clean record ([discovery](https://developer.chrome.com/docs/webstore/discovery)). |
| [Firefox Add-ons](https://extensionworkshop.com/documentation/publish/submitting-an-add-on/) | Submit at addons.mozilla.org, or have Mozilla sign the file and distribute it yourself. | Free. After submission "your add-on is published and available on AMO", although it "may be subject to further review". | [Recommended Extensions](https://extensionworkshop.com/documentation/publish/recommended-extensions/) are curated and evaluated by Firefox staff. |
| [Edge Add-ons](https://learn.microsoft.com/en-us/microsoft-edge/extensions/publish/create-dev-account) | Register in Partner Center, upload, submit. | "There is no registration fee"; certification "can take up to seven business days" ([publish guide](https://learn.microsoft.com/en-us/microsoft-edge/extensions/publish/publish-extension)). | Edge Add-ons site. |
| [Safari](https://developer.apple.com/safari/extensions/) | Convert the WebExtension with Xcode's porting tool and "distribute them on the App Store in the Extensions category". | Needs the Apple Developer Program and App Review (next table). | App Store Extensions category. |

### App stores

| Target | Publish in one line | Review and cost | Discovery and featuring |
|---|---|---|---|
| Apple App Store | Upload a build to App Store Connect and submit for review. | "The Apple Developer Program is 99 USD per membership year"; nonprofits, schools and government bodies can request a waiver ([enrolment](https://developer.apple.com/programs/enroll/)). App Review handles "at least 50% of submissions in less than 24 hours and 90% in less than 48 hours" ([App Review](https://developer.apple.com/distribute/app-review/)). The [Small Business Program](https://developer.apple.com/app-store/small-business-program/) cuts commission to 15% up to 1 million USD in prior-year proceeds. | Use Featuring Nominations in App Store Connect: "a minimum of two weeks notice", and "up to three months in advance" for wider featuring ([getting featured](https://developer.apple.com/app-store/getting-featured/)). |
| Google Play | Create the app in Play Console, complete testing, roll out. | "US$25 one-time registration fee" ([Play Console](https://support.google.com/googleplay/android-developer/answer/6112435)). Personal accounts created after 13 November 2023 "must run a closed test for their app with a minimum of 12 testers who have been opted in continuously for at least 14 days" before production access ([testing rules](https://support.google.com/googleplay/android-developer/answer/14151465)). For certain accounts review takes "up to seven days or longer" ([publishing status](https://support.google.com/googleplay/android-developer/answer/9859751)). Service fees were restructured in 2026 around new versus existing installs, effective 30 June 2026 in the EEA, UK and US; read the [fee page](https://support.google.com/googleplay/android-developer/answer/112622) instead of relying on the old 15%/30% shorthand. | Play search and charts; see [06-consumer-mobile-app.md](../../09-scenarios/06-consumer-mobile-app.md). |
| [F-Droid](https://f-droid.org/docs/Inclusion_Policy/) | Send a merge request with build metadata to `fdroiddata` ([quick start](https://f-droid.org/docs/Submitting_to_F-Droid_Quick_Start_Guide/)). | Free. "All applications in the repository must be Free, Libre and Open Source Software", and F-Droid builds the app from source. | F-Droid client. |
| [Microsoft Store](https://learn.microsoft.com/en-us/windows/apps/publish/partner-center/open-a-developer-account) | Open a Partner Center account and submit. | "There are no registration fees for either account type"; individuals verify with a government ID and selfie, and "the $19 registration fee is waived" ([details](https://learn.microsoft.com/en-us/windows/apps/publish/whats-new-individual-developer)). | Store search. |

Commissions, tax handling and developer agreements are contractual and jurisdiction-specific. Nothing here is legal or tax advice.

### SaaS ecosystems

| Target | Publish in one line | Review and cost | Discovery and featuring |
|---|---|---|---|
| [Slack Marketplace](https://docs.slack.dev/slack-marketplace/slack-marketplace-review-guide) | Submit from your app settings with a demo video of install, use and uninstall. | The app must already be "installed on 10 or more active workspaces". "The preliminary part of the review takes up to 10 business days", "the functional review takes up to 10 weeks for new submissions and 6 weeks for published apps", and Slack is "unable to skip or accelerate the review process in order to coordinate with your launch". Apps that "provide only an MCP server without meaningful in-Slack functionality" are unsuitable ([guidelines](https://docs.slack.dev/slack-marketplace/slack-marketplace-app-guidelines-and-requirements/)). | Slack Marketplace listing. |
| [Notion Marketplace](https://developers.notion.com/guides/connections-and-tokens/public-integrations/marketplace-listing) | Create a public connection with installation scope "Any workspace" (it cannot be changed later), then submit a listing from the Marketplace dashboard. | "Expect to hear back from our team within 5-10 business days via email." | [notion.com/connections](https://www.notion.com/connections) shows install counts and a featured row. |
| Shopify App Store | Register in the Dev Dashboard for "a one-time fee of $19 USD", build, submit ([revenue share](https://shopify.dev/docs/apps/launch/distribution/revenue-share)). | Status moves Draft, Submitted, Reviewed, Published; no review time is stated ([review process](https://shopify.dev/docs/apps/launch/app-store-review/review-process)). "You keep 100% of your first $1,000,000 USD in lifetime gross app revenue, and 85% of earnings above that", plus "a 2.9% processing fee". | [Built for Shopify](https://shopify.dev/docs/apps/launch/built-for-shopify) status brings extra promotion; it needs "a minimum of 50 net installs from active shops on paid plans", five reviews, a minimum rating and performance thresholds ([requirements](https://shopify.dev/docs/apps/launch/built-for-shopify/requirements)). |
| [Zapier](https://docs.zapier.com/integrations/publish/public-integration) | Build in the Platform UI or CLI, test, click Submit for Review. | "There are no fees for publishing an integration." A developer replies "in 1 week or less". You then enter Beta and become public "after 90 days in public beta", or the next business day after one sign-up arrives through your Zapier embed. Read the [publishing requirements](https://docs.zapier.com/integrations/publish/integration-publishing-requirements) first. | App directory of "9,000+ apps"; Partner Program benefits. |
| [Atlassian Marketplace](https://developer.atlassian.com/platform/marketplace/app-approval-guidelines/) | Create the listing, link the Forge app, submit. | "Approvals take 10-15 business days", and "it's common to experience a few rounds". Partner share of gross revenue: Forge 84%, Connect 80%, Data Center 75% from 1 April 2026; Forge 83% and Connect 75% from 1 October 2026; and "100% of gross revenue earned on Forge, up to $1 million in lifetime Forge revenue" since 1 January 2026 ([pricing and billing](https://developer.atlassian.com/platform/marketplace/pricing-payment-and-billing/)). | Marketplace search. |
| [Figma Community](https://help.figma.com/hc/en-us/articles/360042293394-Publish-plugins-to-the-Figma-Community) | Publish from the desktop app with two-factor authentication enabled. | Reviewed before listing; "Approval times vary depending on current volume and the team's availability." | Figma Community. |
| [Raycast Store](https://developers.raycast.com/basics/publish-an-extension) | `npm run build`, then `npm run publish`, which opens a pull request to `raycast/extensions`. | Free; pull-request review. MIT licence and a 512x512 PNG icon are required ([store preparation](https://developers.raycast.com/basics/prepare-an-extension-for-store)). | Raycast Store. |
| [Obsidian](https://github.com/obsidianmd/obsidian-developer-docs/blob/main/en/Plugins/Releasing/Submit%20your%20plugin.md) | Create a GitHub release, sign in at community.obsidian.md, link your GitHub account and submit the repository. | Free. "Your plugin is reviewed automatically and the directory shows guidance". Older tutorials describe a pull request to `obsidianmd/obsidian-releases`; the current docs describe the directory flow. | In-app plugin browser and the website directory. |

Not researched here: Google Workspace Marketplace, Microsoft Teams, Salesforce AppExchange, HubSpot, Stripe Apps, Vercel, Linear and the WordPress plugin directory. Apply the same method: find the official submission page, the review time and the usage threshold before you promise a date. Partnership tactics are in [partnerships-integrations-and-comarketing.md](../amplification/partnerships-integrations-and-comarketing.md).

### Cloud marketplaces

Tier M–L. Worth it when buyers have committed cloud spend to draw down and procurement prefers an existing vendor contract (heuristic); pointless for a free tool.

| Target | Publish in one line | Fees as of Nov 2026 |
|---|---|---|
| [AWS Marketplace](https://docs.aws.amazon.com/marketplace/latest/userguide/user-guide-for-sellers.html) | Register as a seller (requirements depend on where you reside and what you sell), then create a SaaS, AMI or container listing. | Public offers: SaaS 3%, server products (AMI, container, machine learning) 20%. Private offers: 3% under $1M, 2% from $1M to under $10M, 1.5% from $10M and on all renewals. Channel partner private offers add 0.5% ([listing fees](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html)). |
| [Microsoft Marketplace](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/marketplace-commercial-transaction-capabilities-and-considerations) | Create an offer in Partner Center; choose transact, or a free or bring-your-own-licence listing. | "Microsoft charges a 3% standard store service fee" on transact offers, with a 50% discount for private-offer renewals. |
| [Google Cloud Marketplace](https://docs.cloud.google.com/marketplace/docs/partners/get-started) | Join the partner programme, meet the listing requirements, pass a business-case review, publish a production-ready product. | "Variable revenue share model, with revenue share from 3% to as low as 1.5%" by deal size, renewal or migration ([Google Cloud blog](https://cloud.google.com/blog/topics/partners/upgrades-to-google-cloud-marketplace-for-partners)). |

### AI ecosystems

This family moves fastest; treat every row as perishable.

| Target | Publish in one line | Review, cost and rules | Discovery surface |
|---|---|---|---|
| [Hugging Face Hub](https://huggingface.co/docs/hub/models-uploading) | Create a repository, upload with your library's `push_to_hub`, the web interface or git, and add a model card. | Free for public repositories within generous [storage limits](https://huggingface.co/docs/hub/storage-limits). Demos changed: "Static Spaces are free for everyone. Gradio and Docker Spaces run on compute and require a paid plan to create", while free accounts "can still host up to 2 Gradio Spaces running on ZeroGPU" ([Spaces](https://huggingface.co/docs/hub/spaces-overview)). | [Model-card metadata](https://huggingface.co/docs/hub/model-cards) drives the filters on the models page. Follow the [Model Release Checklist](https://huggingface.co/docs/hub/model-release-checklist): one repository per variant, grouped in a collection. |
| [Ollama](https://docs.ollama.com/import) | Add your Ollama public key in settings, then `ollama cp mymodel myuser/mymodel` and `ollama push myuser/mymodel`. | Free; the model lives under your username. Entry to the curated official library is Ollama's decision (unverified). | ollama.com search; `ollama run myuser/mymodel`. |
| [Official MCP Registry](https://modelcontextprotocol.io/registry/about) | Publish the package to npm, PyPI, NuGet or an OCI registry, then `mcp-publisher init`, `mcp-publisher login github`, `mcp-publisher publish` ([quickstart](https://modelcontextprotocol.io/registry/quickstart)). | Free. It hosts metadata only. The name proves ownership: `io.github.<user>/*` through GitHub login, or reverse-DNS through a DNS or HTTP proof ([authentication](https://modelcontextprotocol.io/registry/authentication)); npm packages need `mcpName` in `package.json`, PyPI packages an `mcp-name:` line in the README ([package types](https://modelcontextprotocol.io/registry/package-types)). Still "currently in preview. Breaking changes or data resets may occur before general availability." | Built to be consumed by downstream aggregators and marketplaces, which poll about hourly ([aggregators](https://modelcontextprotocol.io/registry/registry-aggregators)). |
| [GitHub MCP Registry](https://github.com/mcp) | No separate form found: publish to the official registry. GitHub wrote that self-published servers "will automatically appear in the GitHub MCP Registry" ([launch post](https://github.blog/ai-and-ml/github-copilot/meet-the-github-mcp-registry-the-fastest-way-to-discover-mcp-servers/)). | Free. | Surfaced in VS Code (code.visualstudio.com/mcp redirects to it); "sorted by GitHub stars and community activity". |
| [Docker MCP Catalog](https://github.com/docker/mcp-registry) | Pull request with server metadata to `docker/mcp-registry`. | Reviewed. Docker can build, sign and publish your image under the `mcp/` namespace with provenance and an SBOM. | hub.docker.com/mcp and Docker Desktop's MCP Toolkit. |
| [Cline MCP Marketplace](https://github.com/cline/mcp-marketplace) | Open an issue with the repository URL, a 400x400 PNG logo and the reason for inclusion. | Reviewed for community adoption and security, among other criteria. | One-click install inside Cline. |
| [Claude directory](https://claude.com/docs/directory/publish.md) | Submit in the developer portal at claude.ai/directory/manage: a plugin bundle (GitHub repository) or an MCP connector (remote HTTPS server) ([connector submission](https://claude.com/docs/connectors/building/submission.md)). | Needs a paid plan: "Pro, Max, Ultra, Team, or Enterprise. Free accounts can't submit". Automated scan, then human review; "Review time isn't fixed" ([status page](https://claude.com/docs/directory/submission-status.md)). Every tool needs a `title` and a `readOnlyHint` or `destructiveHint` annotation, plus docs, privacy policy, support contact and icon. The portal opened on 25 September 2026 (reported by [Unite.AI](https://www.unite.ai/anthropic-opens-directory-submission-portal-for-claude-plugins/)). | One catalog for claude.ai, Desktop, mobile, Claude Code and Cowork; every entry is eligible for in-chat Suggested Connectors ([directory](https://claude.com/docs/connectors/directory.md)); Verified and Community labels ([verification](https://claude.com/docs/connectors/verification.md)). |
| [Claude Code marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace) | Put `.claude-plugin/marketplace.json` in a git repository; users run `/plugin marketplace add owner/repo`. | Free, instant, no review. Anthropic's own `claude-plugins-official` and `claude-community` marketplaces ([docs](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)) are fed by directory submissions: "Pull requests to this repository are not monitored" ([repository](https://github.com/anthropics/claude-plugins-official)). | `/plugin` discovery inside Claude Code. |
| [OpenAI plugin directory](https://developers.openai.com/plugins/deploy/submission) | Upload a plugin ZIP (MCP connections, skills or both) in the platform dashboard, resolve automated findings, submit for review, publish when approved. | Requires identity or business verification, a privacy policy, support contact and demo credentials. "Plugins may conduct commerce only for physical goods." No review time is stated ([guidelines](https://developers.openai.com/plugins/plugin-guidelines)). | "The universal directory shared by ChatGPT and Codex"; strong plugins "may be eligible for enhanced distribution opportunities, such as directory placement or proactive suggestions". |
| GPT Store | Do not build for it. | "We're planning to retire custom GPTs"; "Personal ChatGPT accounts cannot create or publish new GPTs"; "Standard retirement is scheduled for December 11, 2026", or 28 February 2027 for FedRAMP and approved deferrals ([OpenAI Help](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts)). | Replaced by the plugin directory above. |
| [Gemini CLI extensions gallery](https://geminicli.com/docs/extensions/releasing/) | Public GitHub repository, the topic `gemini-cli-extension`, and `gemini-extension.json` at the root. | Free. No submission: "Our system crawls tagged repositories daily." | geminicli.com extension gallery. |
| [Cursor Marketplace](https://cursor.com/marketplace) | The marketplace lists plugins and has a Publish entry. | Process not verified. | Featured and Recently Added tabs. |
| [n8n](https://docs.n8n.io/connect/create-nodes/deploy-your-node/submit-community-nodes) | Community node: an npm package named `n8n-nodes-*` with the keyword `n8n-community-node-package`; submit it for verification in the Creator Portal. Templates go through the Creator Dashboard ([templates](https://docs.n8n.io/build/ways-of-building-workflows/use-templates)). | "From May 1st 2026, nodes submitted for verification must be published using GitHub Actions with a provenance statement." | Verified nodes are installable from the nodes panel inside n8n. |
| [Make](https://developers.make.com/custom-apps-documentation/app-review/overview) | Publish the custom app, then request review with test scenarios for every module, one of which must return an API error ([request review](https://developers.make.com/custom-apps-documentation/app-review/request-app-review)). | Make's QA team reviews the code; no timeline is published. One developer reported a three-month wait ([dev.to post](https://dev.to/eugeniya_ivanova_4a58eadc/our-make-app-sat-in-review-for-three-months-nobody-was-reviewing-it-4eae); title only, the page refused our fetch, unverified). | On approval the app is available to all Make users. |

Other MCP and agent directories exist; confirm each one's intake before spending time (unverified). How agents choose tools is covered in [ai-and-llm-discovery.md](ai-and-llm-discovery.md) and [04-ai-product-model-or-agent.md](../../09-scenarios/04-ai-product-model-or-agent.md).

### Binary releases and install one-liners

GitHub Releases are the root artefact that most other channels point at ([about releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)). Build every artefact from one tag with one pipeline:

- [GoReleaser](https://goreleaser.com/getting-started/) builds Go, Rust, Zig, Bun, Deno, Node.js and Python projects and can publish to Homebrew, npm, winget, AUR, Nix (NUR), Krew, Scoop, Chocolatey, Flatpak, Docker and the MCP Registry, with SBOMs, signing and notarization.
- [dist](https://github.com/axodotdev/cargo-dist) (cargo-dist) generates its own release workflow, builds archives and shell and PowerShell installers, creates the GitHub Release and uploads to package managers.
- [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) lets Rust users skip compilation: it finds your release binaries from crates.io metadata, "falling back to the quickinstall third-party artifact host" and finally to `cargo install`.
- To serve Node and Python users from a compiled binary, publish per-platform binary packages to npm and platform wheels to PyPI so that `npx` and [`uvx`](https://docs.astral.sh/uv/guides/tools/) ("invokes a tool without installing it") work (heuristic; this is how several Rust-based tools ship).

Put the commands in this order on your site and README: the user's native package manager first, the script installer last. A `curl | sh` line as the only option costs you security-conscious users (heuristic). See [04-docs-quickstart-and-onboarding.md](../../03-assets/04-docs-quickstart-and-onboarding.md).

### Supply-chain trust signals

The trigger for the 2025–2026 tightening was a run of registry account takeovers, including the self-replicating Shai-Hulud worm reported on 14 September 2025 ([GitHub](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/)). The same post dates trusted publishing: PyPI April 2023, RubyGems December 2023, crates.io and npm July 2025. The [OpenSSF guidance](https://repos.openssf.org/trusted-publishers-for-all-package-repositories.html) is the shared specification.

| Signal | What it proves | How to add it | Where users see or verify it |
|---|---|---|---|
| Trusted publishing (OIDC) | Releases come from a named CI workflow, not a stealable token | Configure once per registry: npm, PyPI, crates.io, RubyGems, NuGet, VS Code Marketplace (links in the tables above). crates.io can also enforce a trusted-publishing-only mode. | Mostly invisible, but a precondition for provenance |
| Provenance and attestations | Which repository, commit and workflow built the artefact | npm: automatic with trusted publishing. GitHub: `actions/attest@v4` with `id-token: write` and `attestations: write` ([docs](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations)); free for public repositories. PyPI: [attestations](https://docs.pypi.org/attestations/). | `gh attestation verify FILE -R OWNER/REPO`; `npm audit signatures` |
| Immutable releases | Tags and assets cannot be swapped after publication | Enable [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) on the repository | Release page |
| Container attestations | How the image was built and what is in it | BuildKit adds minimal provenance by default; opt in with `docker buildx build --sbom=true --provenance=mode=max` ([Docker docs](https://docs.docker.com/build/metadata/attestations/)). Sign with [Sigstore cosign](https://docs.sigstore.dev/cosign/signing/overview/) keyless signing. | Registry metadata; `cosign verify` |
| SBOM | The dependency inventory enterprise security teams ask for | GoReleaser SBOMs, BuildKit `--sbom`, or an SBOM attestation with `actions/attest` | Release assets |
| OS code signing | The binary comes from an identified developer | macOS: Developer ID certificate plus notarization so Gatekeeper accepts software distributed outside the Mac App Store ([Apple](https://developer.apple.com/developer-id/)); this needs the 99 USD programme. Windows: [Azure Artifact Signing](https://learn.microsoft.com/en-us/azure/artifact-signing/overview) (documented earlier as Trusted Signing); Public Trust certificates are limited to organisations in listed countries, and "individual developers must be located in the United States or Canada" ([quickstart](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart)). | No Gatekeeper or SmartScreen warning at install |
| SLSA level | Build integrity on a shared scale | L1 provenance exists; L2 signed provenance from a hosted build platform; L3 hardened build platform ([SLSA](https://slsa.dev/spec/v1.0/levels)) | Badge in README |
| OpenSSF Scorecard | Automated checks, each scored 0–10 | Add the Scorecard action and badge ([repository](https://github.com/ossf/scorecard)) | README badge, REST API, deps.dev |
| Verified identity badges | The publisher controls a domain or namespace | pub.dev verified publisher, VS Code verified publisher, NuGet prefix, Maven namespace, Flathub verification, Artifact Hub verified publisher, Chrome Established Publisher | Listing pages |

Tier S minimum: trusted publishing, checksums, GitHub attestations and immutable releases. All four are free.

### Name availability and squatting rules

Run these before you announce a name. Each prints nothing useful, or an error, when the name is free:

```bash
npm view flakehound name            # npm
pip index versions flakehound       # PyPI (or open pypi.org/project/flakehound/)
cargo search flakehound --limit 5   # crates.io
brew info flakehound                # Homebrew core and casks
gem search -re '^flakehound$'       # RubyGems
docker search flakehound --limit 5  # Docker Hub
winget search flakehound            # winget
gh api users/flakehound --jq .login # GitHub user or organisation
```

Then check the domain, the npm scope (`@flakehound`), the Docker Hub and GitHub organisations, VS Code publisher ID and any store where you will list. Namespaced systems (Go module paths, Maven group IDs, MCP server names, JSR scopes) cannot be squatted once you prove ownership.

The rules you must not break:

- **npm**: names are "first-come, first-served" and "intended for immediate and active use"; registering one "simply for the purposes of reserving it for future use" is against the terms ([disputes policy](https://docs.npmjs.com/policies/disputes)). Do not use someone else's trademark ([name guidelines](https://docs.npmjs.com/package-name-guidelines)).
- **PyPI**: similar names are refused, and abandoned or invalid projects are handled under PEP 541 ([name retention](https://docs.pypi.org/project-management/name-retention/)).
- **crates.io**: crates that exist "only to reserve a name for a prolonged period of time" without genuine functionality may be deleted ([RFC 3463](https://rust-lang.github.io/rfcs/3463-crates-io-policy-update.html)).

The clean way to claim a name is to publish a real, working `0.1.0`.

Also check what AI assistants think your install command is. A study of 576,000 generated code samples found that "the average percentage of hallucinated packages is at least 5.2% for commercial models and 21.7% for open-source models", with 205,474 unique invented names ([Spracklen et al.](https://arxiv.org/abs/2406.10279)). If assistants keep inventing the same wrong name for your tool, an attacker can register it; consider publishing a genuine alias package that depends on the real one, and state the canonical install command prominently in your README and docs (inference).

### Listing optimisation and featuring surfaces

A registry page is a landing page you do not control the layout of. What you do control:

- **One name, one sentence, everywhere.** Same package name, same description, same keywords on every registry. Put the search term a stranger would type into the description.
- **Metadata that feeds filters.** VS Code allows up to 30 keywords; JetBrains tags are search filters; Hugging Face metadata drives model filters; JSR and pub.dev compute a visible quality score from documentation and metadata.
- **README as listing.** npm, PyPI and crates.io render it. Lead with what it does, the install line and a 20-second example; see [readme-template.md](../../11-templates/readme-template.md).
- **Links back.** Repository, homepage, docs, issues and funding URLs, so registry visitors can reach assets you own.
- **Store assets.** Icon at the required size (128 px minimum for VS Code, 512x512 for Raycast), screenshots, a privacy policy and a support contact; Chrome notes that search ranks on "metadata from your item's listing page".

Featuring is editorial and cannot be bought on the stores checked: Apple (nominations), Chrome (Featured badge), Firefox (Recommended), Shopify (Built for Shopify), OpenAI ("enhanced distribution"), Claude (Suggested Connectors, automatic). The repeatable input is quality plus usage; nominate with every major release.

## Before you post

- [ ] The name is free on every current and future target, plus the GitHub organisation and domain.
- [ ] One tag triggers one pipeline that builds every artefact (GoReleaser, dist or your own workflow).
- [ ] Trusted publishing is configured for each registry; no long-lived publish tokens remain in CI secrets.
- [ ] Checksums, attestations and, for Tier M–L, an SBOM are attached to the release.
- [ ] macOS binaries are signed and notarized; Windows binaries are signed where you are eligible.
- [ ] Description, keywords, licence, repository and homepage are filled in for every manifest, and the README renders correctly on each registry.
- [ ] Every install one-liner was run on a clean machine: macOS arm64 and x64, Linux glibc and musl, Windows.
- [ ] For gated stores: account created, identity verified, fee paid, icon, screenshots, privacy policy, demo video and test credentials ready.
- [ ] The submission dates are in [channel-submission-tracker.md](../../12-checklists/channel-submission-tracker.md).

## Playbook

1. **T-90 to T-60: choose targets and open accounts.** Use the matrix. Verify identities where that takes days: Apple, Google Play, Microsoft Partner Center, OpenAI platform, Maven namespace, pub.dev publisher. Start the Google Play closed test now. If Slack is in scope, reach 10 active workspaces first; its review alone can take 10 weeks.
2. **T-60 to T-30: claim names honestly.** Publish a working pre-release to each language registry, create the GitHub and Docker Hub organisations and the npm scope.
3. **T-30 to T-14: build the release machine.** One tag, all artefacts, trusted publishing, attestations, signing. Publish a release candidate end to end.
4. **T-28 to T-7: submit to slow reviewers.** Atlassian (10–15 business days), Notion (5–10 business days), Chrome (days to weeks), Edge (up to seven business days), JetBrains, Zapier (reply within a week, then Beta), Apple (review in a day or two; featuring nomination at least two weeks ahead), Claude and OpenAI directories (no stated time, so do not tie the launch to them).
5. **T-7: rehearse.** Clean-machine installs for every command; set the GHCR package to public; confirm listing pages render.
6. **T0: publish `1.0.0`** to every instant target, then check each listing page by hand and update the install section of your site.
7. **T+1 to T+14: open pull requests to curated repositories** that have no notability bar or whose bar you meet: winget, AUR, nixpkgs, conda-forge, Docker MCP Catalog. Publish to the MCP Registry.
8. **T+14 to T+60: graduate.** When you pass the thresholds, submit to homebrew-core (75 stars if a user submits, 225 if you do) and Scoop Main (500 stars and 150 forks) or Extras; apply for Docker-Sponsored Open Source; request verified-publisher badges as waiting periods expire.
9. **T+31 onward (P4): automate and maintain.** Every release republishes everywhere. Watch Repology for stale packages, answer packaging issues within a day, and nominate for featuring with each major version.

Never recruit stars to clear a notability bar; maintainers judge "public interest beyond its author" and fake engagement is covered in [github-discovery-and-trending.md](github-discovery-and-trending.md) and [03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Copy and format examples

Flakehound is the knowledge base's **fictional** running example; none of these packages exist.

Registry metadata (`Cargo.toml`), reused word for word in `package.json` and `pyproject.toml`:

```toml
[package]
name = "flakehound"
description = "Detect, reproduce and explain flaky tests locally and in CI"
license = "MIT"
repository = "https://github.com/flakehound/flakehound"
homepage = "https://flakehound.dev"
keywords = ["testing", "flaky-tests", "ci", "cli"]
categories = ["command-line-utilities", "development-tools::testing"]
```

Install section for the README and site, ordered from native package manager to script:

```bash
brew install flakehound/tap/flakehound          # macOS and Linux
cargo binstall flakehound                       # Rust users, prebuilt binary
npx flakehound@latest run                       # Node users
uvx flakehound run                              # Python users
docker run --rm -v "$PWD:/work" ghcr.io/flakehound/flakehound:1 run
scoop bucket add flakehound https://github.com/flakehound/scoop-bucket
scoop install flakehound                        # Windows
curl --proto '=https' --tlsv1.2 -LsSf https://flakehound.dev/install.sh | sh
```

GitHub Actions users add `- uses: flakehound/flakehound-action@v1` to a workflow.

## After you post

- Open every listing in a private window and run its install command; fix mismatched versions the same day.
- Add registry badges (version, downloads, Scorecard) to the README and link each registry from your install page.
- Subscribe to issues on your packaging repositories (tap, bucket, AUR, feedstock) and thank volunteer packagers publicly.
- Capture: make sure each listing links to the repository, docs and newsletter so borrowed attention can become owned ([01-converting-spikes-into-compounding-assets.md](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
- Cite accepted listings in your amplification ("now in Homebrew core", "available in the Claude directory"); each is a small news hook for [developer-newsletters.md](developer-newsletters.md).

## Metrics and realistic expectations

- **Track** installs or downloads per channel (npm, PyPI, crates.io, Docker pulls, GitHub Release downloads, marketplace installs), the share of each channel in first successful runs, time from tag to availability per channel, and packaging-related issues. Definitions are in [01-metrics-and-kpis.md](../../08-measurement/01-metrics-and-kpis.md).
- **Discount raw download counts.** CI systems, mirrors and bots inflate them, so do not present downloads as users (heuristic).
- **Instant registries** accept everything; the outcome variable is whether anyone searches for you there.
- **Curated repositories** reject projects below their bar, and store reviews usually ask for changes: Atlassian says "it's common to experience a few rounds of the approval process". Plan for one resubmission.
- **Stores with usage-based ranking** reward the launch spike you bring from other channels; a listing published with no outside traffic tends to stay invisible (heuristic).
- No reliable public base rate exists for installs per listing; anyone quoting one is describing a survivor.

## Mistakes that kill it

1. Announcing a name before checking it everywhere, then shipping as `flakehound-cli` on one registry and `flakehound` on another.
2. Publishing a broken `1.0.0` to registries that never forget: crates.io is "generally permanent", pub.dev is "forever", Maven Central is immutable and npm allows unpublishing only for 72 hours.
3. Leaving a long-lived publish token in CI after the registry offers trusted publishing.
4. Self-submitting to homebrew-core below 225 stars, or arguing with maintainers about notability.
5. Pushing to GHCR and never switching the package from private to public.
6. Following pre-2025 tutorials: OSSRH for Maven, classic npm tokens, the Obsidian pull-request flow, the GPT Store, VS Code personal access tokens.
7. Submitting a CLI to Flathub, or a classic-confinement snap without requesting approval.
8. Promising a store launch date you do not control.
9. Publishing empty placeholder packages to reserve names.
10. Shipping unsigned macOS or Windows binaries and losing users at the warning dialog (heuristic).
11. Offering `curl | sh` as the only install path.
12. Listing on fifteen marketplaces and maintaining none; a stale package is worse than no package (heuristic).

## Advanced / Tier M–L tactics

- **Cloud marketplaces as a procurement channel.** List when enterprise buyers ask to pay through committed cloud spend. Model the 3% fee, use private offers for large deals (AWS and Google drop to 1.5–2% at scale) and treat the listing as a sales tool. See [08-enterprise-b2b-or-large-company.md](../../09-scenarios/08-enterprise-b2b-or-large-company.md).
- **Partner and verified programmes.** Docker Verified Publisher (paid), GitHub verified creator (partners only), Built for Shopify, the Zapier Partner Program and Atlassian's Forge economics all trade programme effort for placement or margin.
- **Work with packagers upstream.** The Homebrew policy page points upstream developers to its "Working with Homebrew as an Upstream Project" guide; offer distro maintainers reproducible builds, stable tags and a security contact.
- **Run your own signed apt and yum repositories** once Linux server users matter, so upgrades arrive through the system package manager.
- **Give security teams the paperwork.** SBOMs, attestations, a Scorecard badge and an SLSA claim shorten enterprise reviews.
- **Assign an owner.** One person owns the packaging matrix and the submission tracker; every release notes which channels updated.

## Related

- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md)
- [github-discovery-and-trending.md](github-discovery-and-trending.md)
- [awesome-lists-and-curated-collections.md](awesome-lists-and-curated-collections.md)
- [developer-blogging-platforms.md](developer-blogging-platforms.md)
- [ai-and-llm-discovery.md](ai-and-llm-discovery.md)
- [launch-directories-and-listing-sites.md](../launch-platforms/launch-directories-and-listing-sites.md)
- [partnerships-integrations-and-comarketing.md](../amplification/partnerships-integrations-and-comarketing.md)
- [03-github-repo-and-readme.md](../../03-assets/03-github-repo-and-readme.md)
- [04-docs-quickstart-and-onboarding.md](../../03-assets/04-docs-quickstart-and-onboarding.md)
- [01-launch-readiness-and-time-to-value.md](../../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [01-master-timeline.md](../../05-launch-execution/01-master-timeline.md)
- [04-growth-loops-and-product-led-distribution.md](../../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [01-monetization-models.md](../../07-monetization-and-funding/01-monetization-models.md)
- [01-solo-developer-open-source-tool.md](../../09-scenarios/01-solo-developer-open-source-tool.md)
- [channel-submission-tracker.md](../../12-checklists/channel-submission-tracker.md)

## Sources

Language registries

- [npm: Trusted publishing for npm packages](https://docs.npmjs.com/trusted-publishers) — supported CI providers, CLI and Node versions
- [npm: About access tokens](https://docs.npmjs.com/about-access-tokens) — legacy tokens removed, granular tokens only
- [npm: Staged publishing](https://docs.npmjs.com/staged-publishing) — approval step with 2FA
- [npm: Unpublish policy](https://docs.npmjs.com/policies/unpublish) — 72-hour rule
- [npm: Package name guidelines](https://docs.npmjs.com/package-name-guidelines) — naming and trademark rule
- [npm: Package name disputes](https://docs.npmjs.com/policies/disputes) — first-come and anti-squatting policy
- [GitHub Changelog: npm trusted publishing with OIDC is generally available](https://github.blog/changelog/2025-07-31-npm-trusted-publishing-with-oidc-is-generally-available/) — automatic provenance
- [GitHub Blog: Our plan for a more secure npm supply chain](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/) — Shai-Hulud, trusted publishing timeline
- [JSR docs source: Publishing packages](https://github.com/jsr-io/jsr/blob/main/frontend/docs/publishing-packages.md) — publish commands
- [JSR docs source: Scoring](https://github.com/jsr-io/jsr/blob/main/frontend/docs/scoring.md) — JSR score factors
- [PyPI: Adding a Trusted Publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/) — supported providers
- [PyPI: Creating a project with a Trusted Publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) — pending publishers do not reserve names
- [PyPI: Choosing a project name](https://docs.pypi.org/project-management/choosing-a-name/) — similarity rejection
- [PyPI: Name retention](https://docs.pypi.org/project-management/name-retention/) — PEP 541 policy
- [PyPI: Attestations](https://docs.pypi.org/attestations/) — PEP 740 support
- [uv: Building and publishing a package](https://docs.astral.sh/uv/guides/package/) — `uv build`, `uv publish`
- [uv: Using tools](https://docs.astral.sh/uv/guides/tools/) — `uvx`
- [Cargo book: Publishing on crates.io](https://doc.rust-lang.org/cargo/reference/publishing.html) — permanence, 10 MB limit, commands
- [Rust Blog: crates.io development update, July 2025](https://blog.rust-lang.org/2025/07/11/crates-io-development-update-2025-07/) — trusted publishing launch
- [Rust Blog: crates.io development update, January 2026](https://blog.rust-lang.org/2026/01/21/crates-io-development-update/) — GitLab support, trusted-publishing-only mode
- [Rust RFC 3463: crates.io policy update](https://rust-lang.github.io/rfcs/3463-crates-io-policy-update.html) — name-squatting policy
- [Go: Publishing a module](https://go.dev/doc/modules/publishing) — tag and proxy commands
- [pkg.go.dev: About](https://pkg.go.dev/about) — how packages are added
- [Sonatype Central: Requirements](https://central.sonatype.org/publish/requirements/) — sources, Javadoc, signatures, POM
- [Sonatype Central: Register a namespace](https://central.sonatype.org/register/namespace/) — namespace verification
- [Sonatype Central: Publish portal guide](https://central.sonatype.org/publish/publish-portal-guide/) — validation time
- [Sonatype Central: OSSRH sunset](https://central.sonatype.org/pages/ossrh-eol/) — end of life on 30 June 2025
- [NuGet: Publish a package](https://learn.microsoft.com/en-us/nuget/nuget-org/publish-a-package) — push command
- [NuGet: Trusted Publishing](https://learn.microsoft.com/en-us/nuget/nuget-org/trusted-publishing) — one-hour temporary key
- [NuGet: ID prefix reservation](https://learn.microsoft.com/en-us/nuget/nuget-org/id-prefix-reservation) — visual indicator
- [RubyGems: Publishing your gem](https://guides.rubygems.org/publishing/) — push command, unique names
- [RubyGems: Trusted Publishing](https://guides.rubygems.org/trusted-publishing/) — GitHub Actions flow
- [Packagist: About](https://packagist.org/about) — submission and naming
- [Hex: Publishing a package](https://hex.pm/docs/publish) — commands, licence and docs rules
- [Dart: Publishing packages](https://dart.dev/tools/pub/publishing) — permanence, verified publishers
- [pub.dev: Package scores and pub points](https://pub.dev/help/scoring) — scoring dimensions
- [conda-forge: Contributing packages](https://conda-forge.org/docs/maintainer/adding_pkgs/) — staged-recipes process

OS package managers

- [Homebrew: Package Acceptance Policy](https://docs.brew.sh/Package-Acceptance-Policy) — notability thresholds, third-party taps
- [Homebrew: Acceptable Formulae](https://docs.brew.sh/Acceptable-Formulae) — source, licence and stable-release rules
- [Homebrew: Acceptable Casks](https://docs.brew.sh/Acceptable-Casks) — Gatekeeper requirement
- [Homebrew: How to Create and Maintain a Tap](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap) — `brew tap-new`
- [Homebrew: Adding Software to Homebrew](https://docs.brew.sh/Adding-Software-to-Homebrew) — `brew create` workflow
- [Debian: Work-Needing and Prospective Packages](https://www.debian.org/devel/wnpp/) — Intent To Package
- [Debian Mentors: Introduction for maintainers](https://mentors.debian.net/intro-maintainers/) — sponsorship, quote on self-promotion
- [Fedora: New Package Process for New Contributors](https://docs.fedoraproject.org/en-US/package-maintainers/New_Package_Process_for_New_Contributors/) — review and sponsorship
- [Fedora Copr](https://copr.fedorainfracloud.org/) — build service description
- [ArchWiki: AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines) — rules and git workflow
- [nixpkgs: pkgs/README.md](https://github.com/NixOS/nixpkgs/blob/master/pkgs/README.md) — criteria and `pkgs/by-name`
- [Scoop: Criteria for including apps in the main bucket](https://github.com/ScoopInstaller/Scoop/wiki/Criteria-for-including-apps-in-the-main-bucket) — 500 stars and 150 forks
- [Scoop Extras](https://github.com/ScoopInstaller/Extras) — scope of the Extras bucket
- [Microsoft: Submit packages to Windows Package Manager](https://learn.microsoft.com/en-us/windows/package-manager/package/) — process overview
- [Microsoft: Create your package manifest](https://learn.microsoft.com/en-us/windows/package-manager/package/manifest) — `wingetcreate`
- [Microsoft: Submit your manifest to the repository](https://learn.microsoft.com/en-us/windows/package-manager/package/repository) — validation and refusal right
- [Chocolatey: Moderation](https://docs.chocolatey.org/en-us/community-repository/moderation/) — human review of every version
- [Snapcraft: Publish a snap](https://documentation.ubuntu.com/snapcraft/stable/how-to/publishing/publish-a-snap/) — upload command, automated review
- [Snapcraft forum: Process for reviewing classic confinement snaps](https://forum.snapcraft.io/t/process-for-reviewing-classic-confinement-snaps/1460) — human review for classic
- [Flathub: Submission](https://docs.flathub.org/docs/for-app-authors/submission) — pull-request flow, review time
- [Flathub: Requirements](https://docs.flathub.org/docs/for-app-authors/requirements) — console software excluded
- [Flathub: Verification](https://docs.flathub.org/docs/for-app-authors/verification) — domain verification
- [Repology: About](https://repology.org/docs/about) — cross-distribution tracking

Containers, infrastructure and CI

- [Docker Hub: Usage and limits](https://docs.docker.com/docker-hub/usage/) — pull rate limits
- [Docker: Docker-Sponsored Open Source Program](https://docs.docker.com/docker-hub/repos/manage/trusted-content/dsos-program/) — benefits and eligibility
- [Docker: Verified Publisher Program](https://docs.docker.com/docker-hub/repos/manage/trusted-content/dvp-program/) — paid programme
- [Docker: Official Images](https://docs.docker.com/docker-hub/repos/manage/trusted-content/official-images/) — proposal process
- [Docker: Build attestations](https://docs.docker.com/build/metadata/attestations/) — SBOM and provenance flags
- [GitHub Docs: Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) — push command, default private visibility
- [GitHub Docs: GitHub Packages billing](https://docs.github.com/en/billing/concepts/product-billing/github-packages) — free for public packages
- [Artifact Hub: Repositories guide](https://artifacthub.io/docs/topics/repositories/) — adding repositories, verified publisher
- [Terraform Registry: Publishing providers](https://developer.hashicorp.com/terraform/registry/providers/publishing) — naming and signing
- [Terraform Registry: Publishing modules](https://developer.hashicorp.com/terraform/registry/modules/publish) — naming and tags
- [OpenTofu Registry repository](https://github.com/opentofu/registry) — submission by issue
- [GitHub Docs: Publishing actions in GitHub Marketplace](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace) — immediate, unreviewed publishing
- [GitHub Docs: About GitHub Marketplace for apps](https://docs.github.com/en/apps/github-marketplace/github-marketplace-overview/about-github-marketplace-for-apps) — verified creators, paid plans
- [GitHub Docs: Requirements for listing an app](https://docs.github.com/en/apps/github-marketplace/creating-apps-for-github-marketplace/requirements-for-listing-an-app) — 100 installations for paid apps
- [GitLab Docs: CI/CD components](https://docs.gitlab.com/ci/components/) — catalog publishing
- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) — releases as the root artefact
- [GitHub Docs: Immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) — locked tags and assets
- [GitHub Docs: Use artifact attestations](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations) — `actions/attest`, verification, plan availability

Editors, browsers and app stores

- [VS Code: Publishing Extensions](https://code.visualstudio.com/api/working-with-extensions/publishing-extension) — `vsce`, PAT retirement, verified publisher
- [VS Code: Extension Manifest](https://code.visualstudio.com/api/references/extension-manifest) — 30 keywords, icon size
- [Open VSX wiki: Publishing Extensions](https://github.com/eclipse-openvsx/openvsx/wiki/Publishing-Extensions) — Eclipse account, agreement, `ovsx`
- [JetBrains Marketplace: Approval Guidelines](https://plugins.jetbrains.com/docs/marketplace/jetbrains-marketplace-approval-guidelines.html) — manual review, naming rules
- [JetBrains Marketplace: Uploading a new plugin](https://plugins.jetbrains.com/docs/marketplace/uploading-a-new-plugin.html) — size limit, tags
- [Zed extensions repository](https://github.com/zed-industries/extensions) — review statement
- [Zed: Extension publishing prerequisites](https://zed.dev/docs/extensions/publishing/prerequisites) — ID and licence rules
- [Chrome Web Store: Register your developer account](https://developer.chrome.com/docs/webstore/register) — one-time fee
- [Chrome Web Store: Review process](https://developer.chrome.com/docs/webstore/review-process) — review times
- [Chrome Web Store: Discovery](https://developer.chrome.com/docs/webstore/discovery) — ranking, badges, nomination
- [Firefox Extension Workshop: Submitting an add-on](https://extensionworkshop.com/documentation/publish/submitting-an-add-on/) — publication and later review
- [Firefox Extension Workshop: Recommended extensions](https://extensionworkshop.com/documentation/publish/recommended-extensions/) — curated programme
- [Microsoft Edge: Register as an extension developer](https://learn.microsoft.com/en-us/microsoft-edge/extensions/publish/create-dev-account) — no fee
- [Microsoft Edge: Publish an extension](https://learn.microsoft.com/en-us/microsoft-edge/extensions/publish/publish-extension) — certification time
- [Apple: Safari extensions](https://developer.apple.com/safari/extensions/) — App Store distribution
- [Apple: Enrolment](https://developer.apple.com/programs/enroll/) — 99 USD fee and waivers
- [Apple: App Review](https://developer.apple.com/distribute/app-review/) — review speed
- [Apple: App Store Small Business Program](https://developer.apple.com/app-store/small-business-program/) — 15% commission
- [Apple: Getting featured on the App Store](https://developer.apple.com/app-store/getting-featured/) — nomination lead times
- [Apple: Signing Mac software with Developer ID](https://developer.apple.com/developer-id/) — Gatekeeper and notarization
- [Google Play Console Help: Get started](https://support.google.com/googleplay/android-developer/answer/6112435) — US$25 fee
- [Google Play Console Help: App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465) — 12 testers for 14 days
- [Google Play Console Help: Publishing status](https://support.google.com/googleplay/android-developer/answer/9859751) — review up to seven days
- [Google Play Console Help: Service fees](https://support.google.com/googleplay/android-developer/answer/112622) — 2026 fee structure
- [F-Droid: Inclusion Policy](https://f-droid.org/docs/Inclusion_Policy/) — free software requirement
- [F-Droid: Submitting quick start guide](https://f-droid.org/docs/Submitting_to_F-Droid_Quick_Start_Guide/) — merge-request flow
- [Microsoft: Steps to open a developer account](https://learn.microsoft.com/en-us/windows/apps/publish/partner-center/open-a-developer-account) — no registration fees
- [Microsoft: Free developer registration for individual developers](https://learn.microsoft.com/en-us/windows/apps/publish/whats-new-individual-developer) — fee waiver, ID verification

SaaS ecosystems and cloud marketplaces

- [Slack: Marketplace review guide](https://docs.slack.dev/slack-marketplace/slack-marketplace-review-guide) — 10 workspaces, review timeline
- [Slack: Marketplace guidelines and requirements](https://docs.slack.dev/slack-marketplace/slack-marketplace-app-guidelines-and-requirements/) — unsuitable apps
- [Notion: List your connection on the Notion Marketplace](https://developers.notion.com/guides/connections-and-tokens/public-integrations/marketplace-listing) — eligibility and review time
- [Notion: Connections](https://www.notion.com/connections) — listing layout
- [Shopify: Revenue share](https://shopify.dev/docs/apps/launch/distribution/revenue-share) — fee, revenue share
- [Shopify: App review process](https://shopify.dev/docs/apps/launch/app-store-review/review-process) — statuses
- [Shopify: About Built for Shopify](https://shopify.dev/docs/apps/launch/built-for-shopify) — programme benefits
- [Shopify: Built for Shopify requirements](https://shopify.dev/docs/apps/launch/built-for-shopify/requirements) — install and review minimums
- [Zapier: Public integration publishing guide](https://docs.zapier.com/integrations/publish/public-integration) — fees, review, beta, public phase
- [Zapier: Integration publishing requirements](https://docs.zapier.com/integrations/publish/integration-publishing-requirements) — requirement list
- [Atlassian: App approval guidelines](https://developer.atlassian.com/platform/marketplace/app-approval-guidelines/) — 10–15 business days
- [Atlassian: Pricing, payment and billing](https://developer.atlassian.com/platform/marketplace/pricing-payment-and-billing/) — revenue share rates
- [Figma: Publish plugins to the Figma Community](https://help.figma.com/hc/en-us/articles/360042293394-Publish-plugins-to-the-Figma-Community) — review process
- [Raycast: Publish an extension](https://developers.raycast.com/basics/publish-an-extension) — publish command
- [Raycast: Prepare an extension for Store](https://developers.raycast.com/basics/prepare-an-extension-for-store) — licence and icon
- [Obsidian developer docs: Submit your plugin](https://github.com/obsidianmd/obsidian-developer-docs/blob/main/en/Plugins/Releasing/Submit%20your%20plugin.md) — community directory flow
- [AWS Marketplace: Getting started as a seller](https://docs.aws.amazon.com/marketplace/latest/userguide/user-guide-for-sellers.html) — registration
- [AWS Marketplace: Listing fees](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html) — fee schedule
- [Microsoft Marketplace: Transact capabilities](https://learn.microsoft.com/en-us/partner-center/marketplace-offers/marketplace-commercial-transaction-capabilities-and-considerations) — 3% fee
- [Google Cloud Marketplace: Requirements](https://docs.cloud.google.com/marketplace/docs/partners/get-started) — listing requirements
- [Google Cloud Blog: Upgrades to Google Cloud Marketplace for partners](https://cloud.google.com/blog/topics/partners/upgrades-to-google-cloud-marketplace-for-partners) — variable revenue share

AI ecosystems

- [Hugging Face: Uploading models](https://huggingface.co/docs/hub/models-uploading) — upload paths
- [Hugging Face: Model cards](https://huggingface.co/docs/hub/model-cards) — metadata and discovery
- [Hugging Face: Spaces overview](https://huggingface.co/docs/hub/spaces-overview) — paid plan for Gradio and Docker Spaces
- [Hugging Face: Storage limits](https://huggingface.co/docs/hub/storage-limits) — free public storage
- [Hugging Face: Model release checklist](https://huggingface.co/docs/hub/model-release-checklist) — release practices
- [Ollama: Importing a model](https://docs.ollama.com/import) — push commands
- [MCP Registry: About](https://modelcontextprotocol.io/registry/about) — scope, preview status
- [MCP Registry: Quickstart](https://modelcontextprotocol.io/registry/quickstart) — `mcp-publisher` flow
- [MCP Registry: Authentication](https://modelcontextprotocol.io/registry/authentication) — namespaces
- [MCP Registry: Package types](https://modelcontextprotocol.io/registry/package-types) — ownership verification
- [MCP Registry: Aggregators](https://modelcontextprotocol.io/registry/registry-aggregators) — downstream consumption
- [GitHub MCP Registry](https://github.com/mcp) — the registry surface
- [GitHub Blog: Meet the GitHub MCP Registry](https://github.blog/ai-and-ml/github-copilot/meet-the-github-mcp-registry-the-fastest-way-to-discover-mcp-servers/) — self-publication path, sorting
- [Docker MCP Registry repository](https://github.com/docker/mcp-registry) — contribution flow
- [Cline MCP Marketplace repository](https://github.com/cline/mcp-marketplace) — submission by issue
- [Claude docs: Publish to the directory](https://claude.com/docs/directory/publish.md) — who can submit
- [Claude docs: Submit a connector to the directory](https://claude.com/docs/connectors/building/submission.md) — portal and checklist
- [Claude docs: Track your directory submission](https://claude.com/docs/directory/submission-status.md) — statuses, no fixed review time
- [Claude docs: Connectors directory](https://claude.com/docs/connectors/directory.md) — ranking, Suggested Connectors
- [Claude docs: Connector verification](https://claude.com/docs/connectors/verification.md) — Verified and Community labels
- [Claude Code docs: Create a plugin marketplace](https://code.claude.com/docs/en/plugins/create-marketplace) — own marketplace
- [Claude Code docs: Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md) — official and community marketplaces
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — submissions moved to the portal
- [Unite.AI: Anthropic Opens Directory Submission Portal for Claude Plugins](https://www.unite.ai/anthropic-opens-directory-submission-portal-for-claude-plugins/) — portal launch date (secondary)
- [OpenAI: Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission) — submission flow
- [OpenAI: Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) — verification, commerce, distribution
- [OpenAI Help: Sharing and publishing GPTs](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts) — custom GPT retirement dates
- [Gemini CLI: Release extensions](https://geminicli.com/docs/extensions/releasing/) — gallery indexing
- [Cursor Marketplace](https://cursor.com/marketplace) — existence of plugin marketplace
- [n8n: Submit community nodes](https://docs.n8n.io/connect/create-nodes/deploy-your-node/submit-community-nodes) — naming, provenance rule
- [n8n: Use templates](https://docs.n8n.io/build/ways-of-building-workflows/use-templates) — template submission
- [Make: App review overview](https://developers.make.com/custom-apps-documentation/app-review/overview) — review process
- [Make: Request app review](https://developers.make.com/custom-apps-documentation/app-review/request-app-review) — prerequisites
- [dev.to: Our Make app sat in review for three months](https://dev.to/eugeniya_ivanova_4a58eadc/our-make-app-sat-in-review-for-three-months-nobody-was-reviewing-it-4eae) — anecdote, title only (unverified)

Release tooling and trust

- [GoReleaser: Getting started](https://goreleaser.com/getting-started/) — supported languages and publishers
- [dist (cargo-dist) repository](https://github.com/axodotdev/cargo-dist) — release pipeline and installers
- [cargo-binstall repository](https://github.com/cargo-bins/cargo-binstall) — binary install fallback chain
- [OpenSSF: Trusted publishers for all package repositories](https://repos.openssf.org/trusted-publishers-for-all-package-repositories.html) — shared specification
- [SLSA v1.0: Security levels](https://slsa.dev/spec/v1.0/levels) — build levels
- [Sigstore: Cosign signing overview](https://docs.sigstore.dev/cosign/signing/overview/) — keyless signing
- [OpenSSF Scorecard repository](https://github.com/ossf/scorecard) — checks, scoring, badge
- [Microsoft: What is Artifact Signing?](https://learn.microsoft.com/en-us/azure/artifact-signing/overview) — service description
- [Microsoft: Artifact Signing quickstart](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) — eligibility by country
- [Spracklen et al., "We Have a Package for You!" (arXiv 2406.10279)](https://arxiv.org/abs/2406.10279) — package hallucination rates
