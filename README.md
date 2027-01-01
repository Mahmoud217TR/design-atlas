# Design Atlas

A growing collection of reusable interface patterns, design principles and references, organized by concept rather than video.

Start here, select by kind/tags/summary, then read only the matching entry files. For multi-tag filtering with a checkout:

```bash
python3 scripts/catalog.py search --tag animation --tag navigation
python3 scripts/catalog.py search --tag forms --query validation
python3 scripts/catalog.py search --kind reference --format json
```

Repeated `--tag` values require all tags. `--any-tag` adds an OR group; `--exclude-tag`, `--kind`, `--status` and `--limit` narrow results further. `--query` matches all its words across titles, summaries, tags and aliases. No matching entries is a valid result, not a reason to invent a pattern.

[545 concepts](#catalog), 211 unique sources. Kinds: checklist (13), framework (2), pattern (234), principle (56), reference (240). A reference is a research lead, not an installed skill or endorsement.

`mapped` = caption/source concept identified; `partial` = important evidence missing; `researched` = specific primary references checked; `tested` = implementation verified. No complete audiovisual review or working-code test is claimed for this initial intake. Some entire source lists remain unextracted.

[Design references](DESIGNS.md) · [Reference websites](WEBSITES.md) · [Agent intake rules](AGENTS.md) · [Source ledger](sources/README.md) · [Unfinished extraction](INBOX.md) · [Format and token decisions](docs/FORMAT.md) · [Entry template](templates/entry.md)

## Catalog

| Entry | Kind | Tags | Summary | Status |
|---|---|---|---|---|
| [21st.dev](entries/21st-dev.md) | reference | resources, components, react, animation, ai, discovery | Community component discovery for React interfaces and AI-assisted builds. | researched |
| [23rd](entries/23rd-dev.md) | reference | resources, components, react | Shader/ASCII effect components; know, inspiration only — no licence file. | researched |
| [60fps](entries/60fps-reference.md) | reference | resources, motion-reference | Named motion-reference resource for later identity and suitability review. | partial |
| [8bitcn/ui](entries/8bitcn.md) | reference | resources, components, visual-style, retro | Retro pixel-style components and blocks. | researched |
| [Accordion disclosure groups](entries/accordion-navigation.md) | pattern | navigation, sidebar, content, disclosure | Expand related navigation or content in place. | mapped |
| [Aceternity UI](entries/aceternity-ui.md) | reference | resources, components, react, animation | React, Tailwind and Motion components and sections for landing pages. | researched |
| [Contextual action sheet](entries/action-sheet.md) | pattern | mobile, menus, actions | Present a short set of actions in a focused sheet. | mapped |
| [Active navigation indicator](entries/active-indicator-glide.md) | pattern | animation, microinteraction, navigation, tabs, sidebar, visual-style | Keep current location clear with a selected-item treatment and optional motion. | mapped |
| [Adapt reference code safely](entries/adapt-reference-code.md) | principle | ai, design-tools, components | Isolate a small permissible reference effect rather than importing a full showcase. | mapped |
| [AetherX — technology website](entries/aetherx-design.md) | reference | resources, design-reference, dribbble, technology, product-presentation, hero | Technology-product website study with a focused hero and enquiry path. | mapped |
| [affectUI](entries/affectui.md) | reference | resources, components, react | Agent-operations UI library; reach free tier for React agent surfaces. | researched |
| [Agent step status](entries/agent-step-status.md) | pattern | ai, status, feedback, workflow | Expose a compact sequence of actual workflow steps. | mapped |
| [Agentation](entries/agentation.md) | reference | resources, ai, workflow, react | Click-to-annotate localhost feedback for agents; React-only, know it. | researched |
| [AI analytics — fintech SaaS landing](entries/ai-analytics-fintech-design.md) | reference | resources, design-reference, dribbble, ai, fintech, saas, analytics, dashboard, hero, dark-ui | Fintech SaaS hero reference that previews an analytics interface. | mapped |
| [AI Elements (shadcn/ui)](entries/ai-elements.md) | reference | resources, components, react, ai, chat, shadcn | Copy-in React chat/agent components shaped to the AI SDK message-parts format; successor to Vercel's deprecated AI Elements. | researched |
| [AI work status](entries/ai-work-status.md) | pattern | ai, loading, feedback, animation | Indicate active generation while leaving progress claims grounded in real state. | mapped |
| [AiAf Agents — 3D landing study](entries/aiaf-agents-design.md) | reference | resources, design-reference, dribbble, ai, hero, 3d, animation, branding | AI-agent landing reference using a robot-factory brand metaphor. | mapped |
| [ALTITUDE — mountain cabin-stay reference](entries/altitude-cabin-reference.md) | reference | resources, design-reference, hero, typography, dark-ui, ai | Night mountain cabin-stay site: warm window against blue-black scene, serif headline, booking form and stats. | mapped |
| [Amicro](entries/amicro.md) | reference | resources, components, react | Micro-interactions collection; know, copy single files. | researched |
| [Animata](entries/animata.md) | reference | resources, components, react, animation | Animata component-library reference for later evaluation. | researched |
| [Animate UI](entries/animate-ui.md) | reference | resources, components, react, animation, accessibility | Motion-powered primitives for animated React interface components. | researched |
| [Animated logo hero reveal](entries/animated-logo-hero-reveal.md) | pattern | animation, hero, branding, homepage | Hero that opens with the brand mark animating into place before/with the headline, making identity the first beat. | mapped |
| [Anime.js](entries/anime-js.md) | reference | resources, animation, frontend, vue, scroll | Lightweight framework-agnostic animation engine with modular imports and a visual editor. | researched |
| [Animista](entries/animista.md) | reference | resources, animation, design-tools | CSS animation snippet generator; know it for one-offs. | researched |
| [Antialgorithm](entries/antialgorithm.md) | reference | resources, ai, workflow, inspiration | Agent skill that names the most average first idea, then departs from it for a project-specific reason. | researched |
| [Anticipation](entries/anticipation.md) | principle | ux, interaction-design, animation | Prepare the eye for an upcoming movement. | mapped |
| [Anticipatory pagination](entries/anticipatory-pagination.md) | pattern | pagination, loading, performance, search | Fetch the next page before the user reaches the visible end of results. | mapped |
| [Apache ECharts](entries/apache-echarts.md) | reference | resources, charts, dashboard, data-display, frontend, vue | Framework-agnostic JavaScript chart engine with 20+ chart types and dataset transforms. | researched |
| [Apple-themed design skill](entries/apple-design-skill.md) | reference | resources | Promoted design skill with unverified provenance. | partial |
| [Arc-path add-to-cart flight](entries/arc-path-add-to-cart.md) | pattern | animation, microinteraction, commerce, feedback | The product thumbnail flies along an arc from the add button to the cart, landing as the badge increments. | mapped |
| [Arc UI (uiarc.dev)](entries/arc-ui.md) | reference | resources, react, components, animation, ai, design-systems | React component registry and blocks with agent-facing docs and MCP. | researched |
| [Ariakit](entries/ariakit.md) | reference | resources, accessibility, components | Source account for menu and CSS demonstrations. | researched |
| [asciicn](entries/asciicn.md) | reference | resources, components, react | ASCII glyph engine for React; know, niche accent, no Arabic charset. | researched |
| [assistant-ui](entries/assistant-ui.md) | reference | resources, components, react, ai, chat | Headless React chat primitives with a runtime owning streaming, branching, retries, attachments and tool approvals. | researched |
| [Astryx](entries/astryx.md) | reference | resources, react, components, design-systems, ai | Meta's beta React design system with an agent-oriented CLI and versioned tokens, themes and templates. | researched |
| [Atlassian Design System](entries/atlassian-design-system.md) | reference | resources, design-systems, components, tokens, documentation | Atlassian Design System reference for foundations, tokens and component documentation. | mapped |
| [Atropos JS](entries/atropos-js.md) | reference | resources, animation, components, pointer, vue | Lightweight 3D parallax tilt library with layered depth, vanilla/React/Web Component builds. | researched |
| [Attachment status in a composer](entries/attachment-state.md) | pattern | ai, input, files, feedback | Keep selected files and their processing state visible before sending. | mapped |
| [Avatar fan-out](entries/avatar-fan-out.md) | pattern | animation, microinteraction | Spread overlapping avatars for inspection. | mapped |
| [Awesome DESIGN.md](entries/awesome-design-md.md) | reference | resources, ai, design-systems, branding, design-tools | Collection of brand-inspired Markdown design-system descriptions for coding agents. | researched |
| [Background job completion notification](entries/background-job-notification.md) | pattern | feedback, notifications, loading, ux | Let users continue other work while a durable asynchronous job runs. | mapped |
| [Backgrounds Supply](entries/backgrounds-supply.md) | reference | resources, assets | Named assets resource for later identity and suitability review. | partial |
| [BadtzUI](entries/badtz-ui.md) | reference | resources, components, react | Stale React landing components; noise. | researched |
| [Balanced heading line breaks](entries/balanced-heading-wrap.md) | principle | typography, layout, responsive | Prevent awkward isolated words while keeping responsive headings readable. | mapped |
| [Base and accent color roles](entries/base-and-accent-palette.md) | principle | color, palette, branding | Use dominant, supporting and accent color roles. | mapped |
| [Battery charge feedback](entries/battery-charge-feedback.md) | pattern | status, feedback, animation | Display a charge level together with charging state. | mapped |
| [Beautiful UI](entries/beautiful-ui.md) | reference | resources, components, ai, workflow, chat | AI-interface reference for task status, approvals, chat and contextual workflows. | mapped |
| [Before-and-after comparison](entries/before-after-comparison.md) | pattern | comparison, layout | Present two states so differences are easy to inspect. | mapped |
| [Bencho](entries/bencho.md) | reference | resources, components, react, microinteraction, ai | Interactive React component reference with agent-oriented discovery. | researched |
| [beUI](entries/beui.md) | reference | resources, components, animation, react, build | Animated React and React Native components with MIT core and optional Pro blocks. | researched |
| [Bklit UI](entries/bklit-ui.md) | reference | resources, react, charts, dashboard, components | Animated React/shadcn charts; know it, Vue means port-or-skip. | researched |
| [Blinds menu reveal](entries/blinds-menu-reveal.md) | pattern | animation, navigation, menus | The caption names a segmented blind-like full-screen reveal. | mapped |
| [Blob-shaped full-screen menu reveal](entries/blob-menu-reveal.md) | pattern | animation, navigation, menus | The caption names a liquid-shaped full-screen reveal. This differs in scope from separate gooey action buttons. | mapped |
| [Block wipe page transition](entries/block-wipe-transition.md) | pattern | animation, page-transition, navigation | A grid of blocks wipes across to cover and reveal the next page. | mapped |
| [blocks.so](entries/blocks-so.md) | reference | resources, components, react | Free MIT shadcn app-screen blocks; know it exists, Vue reference only. | researched |
| [Blur-to-clear text reveal](entries/blur-text-reveal.md) | pattern | animation, typography | Resolve soft text into a sharp readable state. | mapped |
| [BoardUI](entries/board-ui.md) | reference | resources, components, react, design-systems, dashboard, charts, ai | React design-system reference for dashboards, charts and agent interfaces. | researched |
| [Start-align long body text](entries/body-text-alignment.md) | principle | typography, alignment, readability | Give long passages a predictable reading edge. | mapped |
| [Bold typography hero reveal](entries/bold-typography-hero-reveal.md) | pattern | animation, hero, typography, homepage | Hero entrance where oversized type itself is the reveal — letters/words arrive as the main event, not decoration. | mapped |
| [Brush-stroke wipe transition](entries/brush-stroke-wipe.md) | pattern | animation, transition, reveal | A painted brush stroke wipes across to reveal the next section or image. | mapped |
| [Button effects catalog](entries/button-effects-catalog.md) | checklist | microinteraction, animation, feedback | 36 named button effects, 30 legible; choose by action weight. | partial |
| [Button-to-progress morph](entries/button-progress-morph.md) | pattern | animation, microinteraction | Transform an action button into its progress display. | mapped |
| [Button to progress morph](entries/button-to-progress.md) | pattern | animation, microinteraction, buttons, forms, loading | The submit button morphs into a progress indicator while the action runs (name clipped in source). | partial |
| [Button-to-tick success morph](entries/button-to-tick.md) | pattern | animation, microinteraction, buttons, forms, feedback | A submit button shrinks, spins and becomes a tick to confirm completion. | mapped |
| [Buzzy](entries/buzzy.md) | reference | resources, ai, media | Media-asset engine with ChatGPT plugin/MCP; know it exists, low benefit for Laravel/Vue work. | researched |
| [Carbon Design System](entries/carbon-design-system.md) | reference | resources, design-systems, components, tokens, documentation | Carbon Design System reference for foundations, tokens and component documentation. | mapped |
| [3D card cluster hero](entries/card-cluster-3d.md) | pattern | animation, hero, 3d, cards, composition | Photo/brand cards stream in 3D, gather into a rotating ring/cluster, then swing around the headline. | mapped |
| [Card surface vocabulary](entries/card-surface-vocabulary.md) | reference | resources, design-reference, instagram, cards, visual-style, layout | Fifteen card treatments compared as presentation variants of one container. | mapped |
| [Depth-focused carousel](entries/carousel-depth.md) | pattern | animation, microinteraction | Emphasize the centered item with layered depth. | mapped |
| [Cassette-inspired audio player](entries/cassette-audio-player.md) | pattern | components, visual-style, animation | Use a cassette-like interface to give playback an understandable physical metaphor. | researched |
| [Chainex — brand proof composition](entries/chainex-brand-proof-composition.md) | reference | resources, design-reference, instagram, social-proof, branding, layout, composition, dark-ui | Dark brand-proof section arranging outer logo tiles around one central brand mark. | mapped |
| [Chainex — crypto interface hero](entries/chainex-crypto-hero.md) | reference | resources, design-reference, instagram, hero, fintech, dashboard, product-presentation, dark-ui | Dark product hero blending left-side positioning with chart and asset-list interface fragments. | mapped |
| [Chamfered menu panel](entries/chamfered-menu-panel.md) | pattern | animation, navigation, menus | Use clipped corners on an opening menu surface. | partial |
| [Chat SDK (Vercel)](entries/chat-sdk.md) | reference | resources, ai, chat, workflow | One TypeScript bot deployed to Slack, Teams, Discord, Telegram, WhatsApp and more, with native JSX cards. | researched |
| [Checkbox-card corner cutout](entries/checkbox-corner-cutout.md) | pattern | css, geometry, forms, experimental | Shape a card corner around a selected check. | mapped |
| [Drawn success confirmation](entries/checkmark-confirmation.md) | pattern | animation, microinteraction, confirmation, settings | Draw a completion mark after an action succeeds. | mapped |
| [Circular hero reveal](entries/circular-hero-reveal.md) | pattern | animation, hero, homepage, geometry | Hero media/copy revealed through an expanding circular mask, often from a focal point or control. | mapped |
| [Circular menu reveal](entries/circular-menu-reveal.md) | pattern | animation, navigation, menus | Reveal navigation through an expanding circle. | mapped |
| [Citation preview](entries/citation-preview.md) | pattern | ai, content, provenance, popover | Let readers inspect the source behind a cited passage. | mapped |
| [Claude Shorts](entries/claude-shorts.md) | reference | resources, ai, animation, 3d | Skill pack rendering code-directed vertical cartoon shorts locally with Three.js and Remotion. | researched |
| [Unambiguous toggle state](entries/clear-toggle-state.md) | pattern | settings, ux, content, accessibility, switch, visual-style | Make the current setting understandable at a glance. | mapped |
| [Clip-reveal testimonial scroll](entries/clip-reveal-testimonial.md) | pattern | animation, layout, content, conversion | Testimonials scale in with a clipping reveal on scroll, with slight image parallax. | mapped |
| [COBE](entries/cobe.md) | reference | resources, animation, hero | ~6KB vanilla WebGL dotted globe; reach scoped for hero globes. | researched |
| [Code copy feedback](entries/code-copy-feedback.md) | pattern | code, clipboard, feedback, microinteraction | Confirm a code-copy action only after the clipboard operation succeeds. | mapped |
| [Coherent brand language](entries/coherent-brand-language.md) | principle | branding, homepage, critique | Give product decisions a consistent visual vocabulary. | mapped |
| [Coherent visual detail](entries/coherent-detail.md) | principle | ux, interaction-design | Judge the accumulated effect of small decisions. | mapped |
| [Searchable command palette](entries/command-palette.md) | pattern | navigation, search, menus, keyboard | Find and run commands through a searchable action surface. | mapped |
| [Law of Common Region](entries/common-region.md) | principle | ux, psychology, layout | Elements inside a shared boundary are perceived as a group. | mapped |
| [Compact island status](entries/compact-island-status.md) | pattern | mobile, feedback, status, animation | Keep a small ongoing status visible in an expandable compact region. | mapped |
| [Compact promotional messaging](entries/compact-promotion.md) | pattern | commerce, search, layout, promotion, content | Keep promotions concise while making the offer and its conditions clear. | mapped |
| [Comparable total price](entries/comparable-total-price.md) | pattern | commerce, search, layout | Give the payable total priority in result cards. | mapped |
| [Emphasize comparison differences](entries/comparison-differences.md) | pattern | comparison, content, layout, ux | Make distinguishing attributes easy to find in a comparison. | mapped |
| [Completion through visual closure](entries/completion-closure.md) | pattern | forms, password, feedback | Close a shape to indicate completion. | mapped |
| [Component specification and handoff](entries/component-documentation.md) | checklist | design-systems, components, documentation, handoff | Document component parts, tokens and content rules for consistent reuse. | mapped |
| [Connected path guide](entries/connected-path-guide.md) | pattern | navigation, hierarchy, workflow, layout | Use a line to clarify related steps or a nested navigation path. | mapped |
| [Consistent card padding](entries/consistent-card-padding.md) | principle | layout, spacing | Use deliberate, consistent interior card spacing. | mapped |
| [Consistent result cards](entries/consistent-result-cards.md) | pattern | commerce, search, layout | Keep comparison fields in the same locations. | mapped |
| [constant performance](entries/constant-performance.md) | reference | resources, website-reference, agency, portfolio, branding | Agency-site reference for services, case work and contact structure. | mapped |
| [Constraint Systems](entries/constraint-systems.md) | reference | resources, design-tools, inspiration, typography | Experimental browser creative tools whose constraints force non-template image and text looks. | researched |
| [Content-first loading](entries/content-first-loading.md) | principle | loading, performance, content, ux | Let useful text arrive without waiting for decorative assets. | mapped |
| [Contextual permission request](entries/contextual-permission-request.md) | pattern | settings, ux | Ask for access when its purpose becomes relevant. | mapped |
| [Continuous route transition](entries/continuous-route-transition.md) | pattern | navigation, loading, animation | Keep a coherent visible surface during navigation rather than flashing an empty frame. | mapped |
| [CopilotKit](entries/copilotkit.md) | reference | resources, ai, chat, vue, react, components | In-app AI copilot and generative-UI runtime with official React, Angular, Vue and React Native support. | researched |
| [CORSO brand identity](entries/corso-brand-reference.md) | reference | resources, design-reference, branding, visual-style | Luxury identity case: leaf-formed C seal, burgundy packaging, embossed topographic lines, signal-red accents. | mapped |
| [coss ui](entries/coss-ui.md) | reference | resources, components, react, forms | Cal.com-associated React controls built with Base UI and Tailwind CSS. | researched |
| [Coverjunkie](entries/coverjunkie.md) | reference | resources, inspiration, typography, composition | Magazine-cover archive for editorial type; free stream suffices. | researched |
| [Craftwork design skill](entries/craftwork-design-skill.md) | reference | resources, ai, design-tools, workflow | Agent skill pairing design-taste guidance with Craftwork font, icon and asset sourcing. | researched |
| [Craftwork](entries/craftwork.md) | reference | resources, components, react, animation, design-resources | Curated design assets and animated React/Tailwind components. | researched |
| [Creative layouts catalog](entries/creative-layouts-catalog.md) | checklist | layout, composition | 12 named web layouts, frame-mapped with cropped labels flagged. | partial |
| [Critical content outside ad-like treatment](entries/critical-content-not-adlike.md) | principle | content, attention, ux | Keep essential notices distinguishable from ignorable promotion. | mapped |
| [Crownz animated hero collection](entries/crownz-animated-hero-collection.md) | reference | resources, hero, animation, composition | Hero demonstration collection with seventeen identified labels and three unextracted items. | partial |
| [Crownz scroll-effect collection](entries/crownz-scroll-effect-collection.md) | reference | resources, animation, scroll, composition | Ten named scroll studies with detailed reconstruction still pending. | partial |
| [Cult UI](entries/cult-ui.md) | reference | resources, components, animation, shadcn, react | shadcn registry of animated React components and niche interface treatments. | researched |
| [Cursor label](entries/cursor-label.md) | pattern | animation, pointer, hover, gallery | The pointer becomes a word such as 'View' over interactive media. | mapped |
| [Cursor spotlight reveal](entries/cursor-spotlight-reveal.md) | pattern | animation, pointer, reveal | Reveal an alternate visual layer through a pointer-centered mask. | mapped |
| [Cursor steering](entries/cursor-steering.md) | pattern | animation, pointer, 3d | Scene elements rotate or lean to steer toward the cursor, like a vehicle following the pointer. | mapped |
| [Curtain navigation reveal](entries/curtain-menu.md) | pattern | animation, navigation, menus | Uncover navigation with a curtain-like layer. | mapped |
| [Curtain page transition](entries/curtain-page-transition.md) | pattern | animation, transition, navigation | A solid colour panel sweeps up to cover the screen and reveals the new page behind it. | mapped |
| [daisyUI](entries/daisyui.md) | reference | resources, components, css, theme, design-systems, vue, dashboard | Pure-CSS semantic component classes and themes as a Tailwind CSS plugin; framework-agnostic, no JavaScript. | researched |
| [Dark-mode surface elevation](entries/dark-surface-elevation.md) | principle | theme, dark-ui, depth, color | Differentiate foreground surfaces from the page background. | mapped |
| [deck.gl](entries/deck-gl.md) | reference | resources, charts, dashboard | GPU large-dataset geo visualisation; know it, big geo data only. | researched |
| [Collapsing deleted row](entries/delete-collapse.md) | pattern | animation, microinteraction | Remove a row while smoothly closing its gap. | mapped |
| [Dembrandt](entries/dembrandt.md) | reference | resources, design-tools, ai, workflow | URL-to-DESIGN.md token extractor; know it, own-site audit only. | researched |
| [Depth and volume cues](entries/depth-cues.md) | principle | ux, interaction-design, animation | Use depth to clarify spatial relationships. | mapped |
| [Design for AI](entries/design-for-ai.md) | reference | resources, ai, workflow | Heavy 4-stage design workflow plugin; know it, borrow ideas. | researched |
| [DESIGN.md loop](entries/design-md-loop.md) | checklist | ai, workflow, design-systems, quality | Extract → Spec → Build → Fix workflow for agent-built UI. | mapped |
| [Design Minis components](entries/design-minis.md) | reference | resources, components, design-tools, ai | Customizable small UI components with prompt-oriented handoff. | researched |
| [Design priorities 2027](entries/design-priorities-2027.md) | checklist | ux, workflow, quality | Nine UI/UX priorities for 2027, caption-mapped as attributed heuristics. | mapped |
| [Design Systems Repo](entries/design-systems-repo.md) | reference | resources, design-systems, inspiration | Stale design-system directory; noise as a current source. | researched |
| [Designer-clothing hero — SYNTH ERA](entries/designer-clothing-hero.md) | reference | resources, design-reference, dribbble, commerce, fashion, hero, product-presentation | Clothing campaign hero reference with product-focused presentation. | mapped |
| [Diagonal-cutout product hero](entries/diagonal-cutout-product-hero.md) | pattern | hero, typography, composition, images, product-presentation, geometry | Pair huge product-name type with diagonal parallelogram image cutouts showing the product in use. | mapped |
| [Diagonal full-screen navigation](entries/diagonal-page-navigation.md) | pattern | animation, navigation, menus, geometry | Whole page moves diagonally as the menu enters diagonally, sharing one slanted motion axis. | mapped |
| [Diagonal testimonial slider](entries/diagonal-testimonial-slider.md) | pattern | animation, layout, content, conversion | Horizontal testimonial scroll where cards travel diagonally and only the active quote is in focus. | mapped |
| [Diagram Design](entries/diagram-design.md) | reference | resources, ai, design-tools, documentation, diagrams | Agent skill producing brand-matched editorial diagrams as self-contained HTML and inline SVG. | researched |
| [Dissolve UI](entries/dissolve-ui.md) | reference | resources, components, react | Particle-dust component engine for RN/web; know, reach only for React Native. | researched |
| [Scroll-driven dither burst](entries/dither-burst.md) | pattern | animation, scroll, particles, images | Transition a dotted image into a directional burst on scroll. | mapped |
| [Doherty Threshold](entries/doherty-threshold.md) | principle | ux, psychology, performance | Feedback within ~400ms keeps users in flow; beyond it, show progress. | mapped |
| [dqnamo Lab (formerly The Kitchen)](entries/dqnamo-lab.md) | reference | resources, components, react, animation, visual-style | Reference collection of tactile and physical-metaphor interface experiments. | researched |
| [Lifted drag and reorder](entries/drag-lift-reorder.md) | pattern | animation, microinteraction, drag, lists | Lift a dragged card while siblings make space. | mapped |
| [Drawn underline](entries/drawn-underline.md) | pattern | animation, microinteraction, typography | A link underline draws itself in on hover or focus instead of appearing. | mapped |
| [Ease motion deliberately](entries/easing.md) | principle | ux, interaction-design, animation | Shape acceleration and deceleration to fit the task. | mapped |
| [Easings.net](entries/easings-net.md) | reference | resources, animation, design-tools | 30 easing curves with previews and copyable values; know it. | researched |
| [Edge-glow loading indicator](entries/edge-glow-loading.md) | pattern | animation, microinteraction, loading, feedback | A glow travels the screen or card edge while work is in progress. | mapped |
| [Elastic pull](entries/elastic-pull.md) | pattern | animation, microinteraction, gestures, physics | A dragged element stretches with resistance and springs back on release. | mapped |
| [Eldora UI](entries/eldora-ui.md) | reference | resources, components, animation, react | Eldora UI component-library reference for later evaluation. | researched |
| [Email Inspire](entries/email-inspire.md) | reference | resources, inspiration, content | Marketing-email corpus and search; know it, reach only for a launch-email job. | researched |
| [Emil Kowalski design engineering skills](entries/emil-kowalski-resources.md) | reference | resources, ai, animation, interaction-design, design-tools | MIT agent skills encoding Emil Kowalski's animation and interface-craft judgement. | researched |
| [Soft error shake](entries/error-shake.md) | pattern | animation, microinteraction, forms, feedback | A wrong entry shakes its field once to signal rejection in place. | mapped |
| [EvilCharts](entries/evilcharts.md) | reference | resources, react, charts, dashboard, animation, components | Animated visualizations for React/shadcn built on Recharts or Apache ECharts. | researched |
| [Exaggerated feedback](entries/exaggerated-feedback.md) | principle | ux, interaction-design, animation | Amplify a response when subtle feedback would be missed. | mapped |
| [Exit transition](entries/exit-transition.md) | principle | animation, interaction-design | Give departing content a clear and bounded visual exit. | mapped |
| [Expanding hero reveal](entries/expanding-hero-reveal.md) | pattern | animation, hero, homepage | Introduce a hero through a growing reveal area. | partial |
| [Expandable labeled rail](entries/expanding-rail.md) | pattern | navigation, sidebar, animation, dashboard | Switch between an icon dock and labeled navigation. | mapped |
| [Expanding search field](entries/expanding-search.md) | pattern | animation, microinteraction, search | Unfold a search icon into an editable field. | mapped |
| [Exploded view on scroll](entries/exploded-view-scroll.md) | pattern | animation, scroll, product-presentation | Separate a product or diagram into layers as the user scrolls. | mapped |
| [Expo Skills](entries/expo-skills.md) | reference | resources, mobile, ai | Official Expo agent skills; know now, first install if mobile starts. | researched |
| [Eyecandy](entries/eyecandy.md) | reference | resources, motion-reference, inspiration, video, design-tools | Visual-technique library naming and illustrating filmmaking camera and editing moves. | researched |
| [Fade-and-rise reveal](entries/fade-up-reveal.md) | pattern | animation, typography | Combine a short upward entrance with increasing opacity. | mapped |
| [Familiar interaction conventions](entries/familiar-interaction.md) | principle | ux, interaction-design | Reuse expectations users already bring. | mapped |
| [Fancy Components](entries/fancy-components.md) | reference | resources, components, react, animation | Playful React components and microinteractions. | researched |
| [Fibonacci palette exploration](entries/fibonacci-color-palette.md) | principle | color, palette, exploration | Explore number-driven color relationships. | partial |
| [Field-specific keyboard and autofill](entries/field-specific-input-affordance.md) | pattern | forms, input, mobile, ux | Match mobile entry hints and autofill to the value users are entering. | mapped |
| [Film grain overlay](entries/film-grain-overlay.md) | pattern | visual-style, texture, backgrounds | Animated noise grain over flat colour for a printed, photographic texture. | mapped |
| [Fintech 3D hero — FANCY](entries/fintech-3d-hero-fancy.md) | reference | resources, design-reference, dribbble, fintech, hero, 3d, animation | Fintech hero reference presented as a 3D animation study. | mapped |
| [Fintech 3D landing — FANCY](entries/fintech-3d-landing-fancy.md) | reference | resources, design-reference, dribbble, fintech, landing-page, 3d, animation | Fintech landing-page study listed separately from the hero shot. | mapped |
| [Fisheye dock](entries/fisheye-dock.md) | pattern | navigation, animation, dock | Magnify a focused dock item relative to its neighbors. | partial |
| [Target size and distance](entries/fitts-targets.md) | principle | ux, interaction-design | Consider how far and how precisely users must point. | mapped |
| [Floating-islands layout](entries/floating-islands-layout.md) | pattern | layout, composition | Place related panels in visibly separated islands. | mapped |
| [Floating sidebar panel](entries/floating-sidebar.md) | pattern | navigation, sidebar | Present navigation as a detached surface. | mapped |
| [Fluent 2](entries/fluent2-design-system.md) | reference | resources, design-systems, components, tokens, documentation | Fluent 2 reference for foundations, tokens and component documentation. | mapped |
| [Folding menu rows](entries/folding-menu-rows.md) | pattern | animation, menus, navigation, layout | Unfold successive menu rows while making room in the surrounding layout. | mapped |
| [Follow-through and settling](entries/follow-through.md) | principle | ux, interaction-design, animation | Let secondary parts settle after the main movement. | mapped |
| [Font in Logo](entries/font-in-logo.md) | reference | resources, assets | Named assets resource for later identity and suitability review. | partial |
| [Fontshare](entries/fontshare.md) | reference | resources, typography, design-tools | Indian Type Foundry font catalog with separate open and proprietary free-font licenses. | researched |
| [Footer reveal](entries/footer-reveal.md) | pattern | animation, scroll, footer | The footer is uncovered as the page content scrolls away over it. | mapped |
| [Eight footer treatment references](entries/footer-treatment-collection.md) | reference | resources, footer, inspiration, visual-style | Named footer directions with sampled scenic examples for further visual study. | partial |
| [Footer](entries/footer.md) | reference | resources, inspiration | Named inspiration resource for later identity and suitability review. | partial |
| [Forgiving input handling](entries/forgiving-input.md) | principle | ux, interaction-design | Accept reasonable input variations and normalize clearly. | mapped |
| [Framer](entries/framer.md) | reference | resources, website-reference, design-tools, homepage, product-demos | Website-builder reference for design-tool demonstrations and examples. | mapped |
| [Frequency-sensitive animation](entries/frequency-sensitive-motion.md) | principle | ux, interaction-design, animation | Reduce animation overhead for frequently repeated actions. | mapped |
| [Frontend Design plugin](entries/frontend-design.md) | reference | resources, ai, design-tools, workflow | Anthropic's official Claude skill for committing to an aesthetic direction before building UI. | researched |
| [Frontend Slides](entries/frontend-slides.md) | reference | resources, ai, design-tools, presentation | Agent skill generating animated single-file HTML decks with PPTX import and PDF export. | researched |
| [Future Clinic — 3D landing study](entries/future-clinic-design.md) | reference | resources, design-reference, dribbble, healthcare, landing-page, 3d, animation | Clinic landing reference presented as a 3D animation study. | mapped |
| [Futuristic Samurai — website concept](entries/futuristic-samurai-design.md) | reference | resources, design-reference, dribbble, hero, typography, futuristic, dark-ui | Website concept combining cyberpunk and samurai visual themes. | mapped |
| [Fuzzy character footer study](entries/fuzzy-footer-reference.md) | reference | resources, design-reference, instagram, footer, branding, characters | A restrained footer link area sits above a large wordmark with several bright furry character shapes overlapping it. | mapped |
| [Gallery stretch accordion](entries/gallery-stretch-accordion.md) | pattern | animation, layout, gallery, hover | The hovered or focused gallery photo widens while siblings compress to make room. | mapped |
| [Audit generic design conventions](entries/generic-design-audit.md) | checklist | critique, ai-design, branding | Review repeated defaults for purpose and credibility. | mapped |
| [Genie-effect dismiss](entries/genie-dismiss.md) | pattern | animation, microinteraction, menus, feedback | A card warps and is sucked toward its dismissal point as it closes. | mapped |
| [Geometry-matched skeleton](entries/geometry-matched-skeleton.md) | pattern | search, ux, loading, layout | Reserve the shape of incoming results while loading. | mapped |
| [Get ui — 3D landing concept](entries/get-ui-design.md) | reference | resources, design-reference, dribbble, landing-page, 3d, animation | UI landing concept saved for later composition and motion review. | mapped |
| [GetLayers](entries/getlayers.md) | reference | resources, 3d, animation, ai, design-tools | Cinematic templates, sections, 3D scenes, backgrounds and gradients as rebuild prompts; source/Figma/MCP on paid tiers; free layers commercially licensed. | researched |
| [Giant-type hero](entries/giant-type-hero.md) | pattern | hero, typography, composition | Make oversized typography the main hero element. | mapped |
| [Glass folder-card study](entries/glass-folder-cards-reference.md) | reference | resources, design-reference, instagram, cards, files, glass | Three folder-shaped cards overlap image previews with translucent fronts, short labels and compact action controls. | mapped |
| [Glass logo-reveal study](entries/glass-logo-reveal-reference.md) | reference | resources, design-reference, instagram, branding, animation, glass | A blue mark is partly covered by rounded translucent regions with bright glass-like edges. | mapped |
| [Goal-Gradient Effect](entries/goal-gradient-effect.md) | principle | ux, psychology, progress | People accelerate as a goal nears; show progress and remaining steps. | mapped |
| [Gooey menu expansion](entries/gooey-menu.md) | pattern | animation, menus, navigation | Separate a compact menu trigger into connected blob-like action items. | mapped |
| [GridStack](entries/gridstack.md) | reference | resources, dashboard, vue, layout | Drag/resize dashboard grid with Vue wrapper and full RTL; reach. | researched |
| [Growing card into page](entries/growing-card-page.md) | pattern | animation, transition, cards, navigation | A tapped card expands into the destination page, preserving identity across the route change. | mapped |
| [GSAP](entries/gsap.md) | reference | resources, animation, scroll, ai | Scroll and timeline animation library; official skills cover ScrollTrigger pin/scrub and framework cleanup. | researched |
| [Hairline](entries/hairline.md) | reference | resources, animation, components, ai, vue, pointer | Pointer-reactive isometric line figures as a zero-dependency library plus figure-generating agent skills. | researched |
| [Hallmark](entries/hallmark.md) | reference | resources, ai, design-tools, critique | Anti-AI-slop design skill (Nutlope/hallmark); reach scoped for marketing pages and heroes. | researched |
| [Supplementary haptic feedback](entries/haptic-feedback.md) | pattern | mobile, feedback, accessibility | Pair a meaningful UI event with an optional tactile response. | mapped |
| [HextaUI](entries/hextaui.md) | reference | resources, components, react, ai, chat, shadcn | Assembled copy-in React chat/agent blocks (thread, tool calls, streaming markdown, voice) on shadcn/ui. | researched |
| [Choice complexity](entries/hick-choices.md) | principle | ux, interaction-design | Reduce unnecessary decision complexity. | mapped |
| [Hold to confirm](entries/hold-to-confirm.md) | pattern | animation, microinteraction, confirmation, destructive-actions | Require a sustained press with reversible progress. | mapped |
| [Hold to delete](entries/hold-to-delete.md) | pattern | animation, microinteraction, gestures, feedback | Pressing and holding fills a progress ring; completing the hold deletes, releasing cancels. | mapped |
| [Honeycomb grid](entries/honeycomb-grid.md) | pattern | layout, grid, geometry | Arrange content using a hexagonal-cell motif. | mapped |
| [HorizonX](entries/horizonx.md) | reference | resources, design-tools, 3d, shaders, components, inspiration | Design-asset and component collection across UI kits, textures and shaders. | researched |
| [Hover.dev](entries/hover-dev.md) | reference | resources, react, components, animation | Animated React/Tailwind copy-paste sections; know it, do not buy. | researched |
| [Directional hover intent](entries/hover-intent.md) | pattern | navigation, menus, pointer | Keep submenus usable during diagonal pointer travel. | partial |
| [Httpster](entries/httpster.md) | reference | resources, inspiration, typography | Typographic/minimal site archive, static since May 2025; know it. | researched |
| [Huashu Design](entries/huashu-design.md) | reference | resources | Named design resource; canonical project unresolved. | partial |
| [Transient HUD feedback](entries/hud-feedback.md) | pattern | mobile, feedback, overlay | Show a compact temporary status overlay for an immediate adjustment. | mapped |
| [Persistent icon rail](entries/icon-rail.md) | pattern | navigation, sidebar | Keep compact top-level navigation visible. | mapped |
| [Icon swap toggle](entries/icon-swap-toggle.md) | pattern | animation, microinteraction, navigation, menus | A control icon morphs/swaps into its opposite-state icon, e.g. hamburger to close. | mapped |
| [Iconly](entries/iconly.md) | reference | resources, assets | Named assets resource for later identity and suitability review. | partial |
| [The Illusion of Life](entries/illusion-of-life.md) | reference | resources | Animation-principle book credited by the source. | partial |
| [Illustrated brand footer](entries/illustrated-footer.md) | pattern | footer, branding, illustration, composition | Pair usable footer navigation with a brand-specific scenic illustration. | mapped |
| [Reserve image space](entries/image-space-reservation.md) | pattern | frontend, quality, layout, performance | Keep image loading from shifting surrounding layout. | mapped |
| [Contrast scrim beneath image text](entries/image-text-scrim.md) | pattern | images, typography, color, accessibility | Separate text from variable photo detail with a local shading layer. | mapped |
| [Cursor image trail](entries/image-trail.md) | pattern | animation, pointer, gallery, hover | Images spawn along the pointer path and fade, leaving a trail. | mapped |
| [Image variation choice](entries/image-variation-choice.md) | pattern | ai, images, comparison, selection | Present alternatives while preserving the original generation context. | mapped |
| [Impeccable](entries/impeccable.md) | reference | resources, ai, design-tools, critique, quality | Design skill for coding agents with a shared command vocabulary and a deterministic anti-slop detector. | researched |
| [Incremental results](entries/incremental-results.md) | pattern | loading, search, streaming, feedback | Display validated partial results as they become available. | mapped |
| [Resolve theme before first paint](entries/initial-theme-resolution.md) | pattern | frontend, quality, theme | Avoid briefly rendering the wrong theme. | mapped |
| [Inline ghost suggestion](entries/inline-suggestion.md) | pattern | ai, input, content, suggestions | Preview a suggested continuation while keeping acceptance explicit. | mapped |
| [Input format guidance](entries/input-format-guidance.md) | pattern | forms, content, validation | Explain a constrained input format before submission. | mapped |
| [Instanced mesh field](entries/instanced-mesh-field.md) | pattern | 3d, animation, performance, webgpu | Thousands of repeated 3D objects rendered as one instanced draw call forming a field or pattern. | mapped |
| [Intent-based prefetch](entries/intent-based-prefetch.md) | pattern | loading, performance, navigation, ux | Prepare likely destinations before the navigation request. | mapped |
| [Intent UI](entries/intent-ui.md) | reference | resources, components, react, accessibility, forms | Customizable React Aria components styled with Tailwind CSS. | researched |
| [Interactive portfolio binder](entries/interactive-portfolio-binder.md) | pattern | animation, portfolio, navigation, 3d, layout | Portfolio presented as a ring-binder: tabbed pages flip in 3D between projects. | mapped |
| [Interface Design (Dammyjay93)](entries/interface-design.md) | reference | resources, ai, workflow, dashboard | Persistent design-memory skill for product UI; reach scoped, dashboards/admin. | researched |
| [Interfaces Skills](entries/interfaces-skills.md) | reference | resources, ai, workflow, quality | Exact-rule interface audit skills; reach as one audit layer only. | researched |
| [Interruptible motion](entries/interruptible-motion.md) | principle | animation, interaction-design, ux | Respond to new input while an earlier transition is still running. | mapped |
| [Ithaca Protocol](entries/ithaca-protocol.md) | reference | resources, website-reference, technology, homepage | Saved protocol website awaiting rendered visual review. | partial |
| [Jiggle edit-mode cue](entries/jiggle-edit-mode.md) | pattern | mobile, animation, editing, feedback | Signal that items are available for arrangement or editing. | mapped |
| [KELDER — dark fintech site reference](entries/kelder-fintech-reference.md) | reference | resources, design-reference, fintech, dark-ui, dashboard, ai | Dark navy treasury/fintech site with lime chips and card-grid bar charts, distributed as a GetLayers rebuild prompt. | mapped |
| [Key-pose animation](entries/key-pose-animation.md) | principle | ux, interaction-design, animation | Define meaningful poses before intermediate motion. | mapped |
| [Kibo UI](entries/kibo-ui.md) | reference | resources, components, react, application-ui | Composable React components extending shadcn/ui for richer application features. | researched |
| [Kobra](entries/kobra.md) | reference | resources, react, components, animation, microinteraction, feedback | React component resource pairing interaction motion with optional sound cues. | researched |
| [KokonutUI](entries/kokonut-ui.md) | reference | resources, components, react, animation, ai, chat | Open-source copy-in React components centred on AI chat and agent interfaces. | researched |
| [Label-preserving navigation collapse](entries/label-preserving-navigation-collapse.md) | pattern | navigation, tabs, scroll, animation, content | Keep destination names when compacting a navigation bar. | mapped |
| [Label text morph on state change](entries/label-text-morph.md) | pattern | animation, microinteraction, feedback, confirmation | A control label morphs into its completed-state wording with a checkmark, in place. | mapped |
| [Audience-led landing-page sequence](entries/landing-page-sequence.md) | framework | content, landing-page, conversion, hierarchy | Order explanation, proof and calls to action around the visitor’s decision. | mapped |
| [Large-type navigation](entries/large-type-navigation.md) | pattern | animation, navigation, menus | The caption recommends oversized navigation links for portfolio or agency contexts; the sampled frame makes the links the dominant content. | mapped |
| [Laws of UX](entries/laws-of-ux.md) | reference | resources, ux | Referenced collection of UX principles. | partial |
| [Layered drawer navigation](entries/layered-drawer-navigation.md) | pattern | animation, navigation, menus | Menu descends from the top in successive colored layers, one after another. | mapped |
| [Layered photographic wordmark](entries/layered-photo-wordmark.md) | pattern | hero, typography, composition, images | Combine large readable type and a foreground subject to create a depth-aware hero. | mapped |
| [Layout transition](entries/layout-transition.md) | principle | animation, interaction-design | Animate meaningful position changes when a layout updates. | mapped |
| [Lenis](entries/lenis.md) | reference | resources, scroll | Named scrolling tool in the observed resource list. | partial |
| [libraries.dev](entries/libraries-dev.md) | reference | resources, components, react | Jakub Antalik React effect libraries; reach for AI-effect accents, free tier sufficient. | researched |
| [Liquid Glass UI (identity pending)](entries/liquid-glass-ui.md) | reference | resources, components, material, visual-style | Named refraction-oriented UI library requiring exact project identification. | partial |
| [Liquid like feedback](entries/liquid-like-fill.md) | pattern | animation, microinteraction | Fill a favorite icon with a settling liquid effect. | mapped |
| [Liquid section transition](entries/liquid-section-transition.md) | pattern | animation, transition, distortion | Distort the transition between sections with a fluid visual handoff. | mapped |
| [Liquid type page transition](entries/liquid-type-transition.md) | pattern | animation, page-transition, typography, webgl | Type melts/flows between pages with a liquid distortion. | mapped |
| [Ongoing activity status](entries/live-activity-status.md) | pattern | mobile, feedback, status | Expose changing progress for an ongoing task without reopening its full screen. | mapped |
| [Liveline](entries/liveline.md) | reference | resources, react, charts, dashboard | React real-time canvas line/candle charts, pre-1.0; know it. | researched |
| [Loader patterns](entries/loader-patterns.md) | checklist | animation, loading, microinteraction | 16 named loading states; choose by wait length and context, not novelty. | partial |
| [Logo Design Skill](entries/logo-design-skill.md) | reference | resources | Named logo resource; canonical project unresolved. | partial |
| [Logo-switcher testimonial](entries/logo-switcher-testimonial.md) | pattern | animation, layout, content, conversion | Testimonials paired with person/project imagery, switched via client logos with an animated transition. | mapped |
| [Logo to Use](entries/logo-to-use.md) | reference | resources, assets | Named assets resource for later identity and suitability review. | partial |
| [Long-content overflow and recovery](entries/long-content-overflow.md) | pattern | content, layout, responsive, accessibility | Keep unpredictable names inside their layout while preserving the full value. | mapped |
| [Long-press contextual menu](entries/long-press-menu.md) | pattern | touch, menus, gestures | Reveal actions attached to a specific item after a sustained press. | mapped |
| [Looping video hero background](entries/looping-video-hero.md) | pattern | hero, animation, video, performance | Use a short pre-rendered visual loop instead of an unnecessary interactive 3D renderer. | mapped |
| [LottieFiles motion design skill](entries/lottie-motion-design-skill.md) | reference | resources, ai, animation, design-tools | Duration/easing tables, motion personalities and Disney-principles adaptation for UI agents. | researched |
| [Lottie](entries/lottie.md) | reference | resources, animation | Lottie format and LottieFiles library; know it, free-tier commercial traps. | researched |
| [Lucide](entries/lucide.md) | reference | resources, design-tools, vue, components | Default open-source icon set with Vue package; reach, flip RTL manually. | researched |
| [Magic Cursor](entries/magic-cursor.md) | reference | resources, ai, design-tools, workflow | Proprietary infinite-canvas app where agents edit a running site in place on localhost. | researched |
| [Magic UI](entries/magic-ui.md) | reference | resources, components, react, animation, shadcn | Animated React components and effects intended to complement shadcn/ui. | researched |
| [Magnetic button](entries/magnetic-button.md) | pattern | animation, microinteraction | Pull a button and label toward the pointer. | mapped |
| [Magnifier lens](entries/magnifier-lens.md) | pattern | animation, pointer, zoom, gallery | A lens follows the pointer, magnifying the content beneath it. | mapped |
| [Marquee rows](entries/marquee-rows.md) | pattern | animation, layout, marquee | Present repeating content in moving rows. | partial |
| [Masked-panel testimonial](entries/masked-panel-testimonial.md) | pattern | animation, layout, content, conversion | Full-screen testimonial centered while image containers expand/shrink around it on scroll. | mapped |
| [Masked text reveal](entries/masked-text-reveal.md) | pattern | animation, typography | Uncover text through an animated clipping or masking region. | mapped |
| [mcpcn](entries/mcpcn.md) | reference | resources, components, react | Blocks for UI inside MCP/ChatGPT hosts; know, reach only if building an MCP app. | researched |
| [Meaningful task ending](entries/meaningful-end-state.md) | principle | feedback, completion, ux | Give the completed task a clear and useful final state. | mapped |
| [Measured task progress](entries/measured-task-progress.md) | pattern | loading, feedback, status | Report real measurable progress for long operations. | mapped |
| [MeltKit](entries/meltkit.md) | reference | resources, design-tools, backgrounds, animation | Desktop tool for creating and exporting animated backgrounds. | researched |
| [MengTo build-threejs-scroll-worlds skill](entries/mengto-skills.md) | reference | resources, ai, 3d, animation, scroll | Agent skill procedure for one persistent Three.js world traversed by deterministic scroll. | researched |
| [Menu open catalog](entries/menu-open-catalog.md) | checklist | navigation, menus, microinteraction, animation | 42 ways to open a menu plus 7 caption rules; naming index, not 42 concepts. | partial |
| [Micro-interaction catalog](entries/micro-interaction-catalog.md) | checklist | animation, microinteraction | 42 named micro-interactions mapped to existing entries; cropped labels flagged. | partial |
| [MiniMax shader-dev skill](entries/minimax-shader-dev.md) | reference | resources, ai, animation, 3d, shaders | Agent skill for bespoke raw-GLSL/WebGL2 shader effects from technique references. | researched |
| [Mobbin](entries/mobbin.md) | reference | resources, motion-reference, inspiration, ux, user-flows | Reference library of shipped app and website interfaces. | researched |
| [Mobile MCP](entries/mobile-mcp.md) | reference | resources, mobile, ai | Agent control/checking of mobile devices via MCP; know now, Android reach if mobile starts. | researched |
| [Modulify](entries/modulify.md) | reference | resources, build | Named build resource for later identity and suitability review. | partial |
| [Mona Sans & Hubot Sans](entries/mona-sans.md) | reference | resources, website-reference, typography, font, variable-fonts | Font specimen reference for variable typography and type exploration. | mapped |
| [Morphing image navigation](entries/morphing-image-navigation.md) | pattern | animation, navigation, menus, images | Menu morphs open with images entering; choosing a link morphs again with new images. | mapped |
| [Mosaic shuffle](entries/mosaic-shuffle.md) | pattern | animation, layout, grid | Explore rearranging a tiled content composition. | partial |
| [Motion along arcs](entries/motion-arcs.md) | principle | ux, interaction-design, animation | Use curved paths when they clarify a movement. | mapped |
| [Motion Brew](entries/motion-brew.md) | reference | resources, components, animation, react, microinteraction | Free MIT React product-surface cards and micro-interactions, one self-contained file per component. | researched |
| [Contextual motion duration](entries/motion-duration.md) | principle | ux, interaction-design, animation | Keep duration appropriate to distance and frequency. | mapped |
| [Six footer motion references](entries/motion-footer-collection.md) | reference | resources, footer, animation, scroll, inspiration | Named footer motion treatments from GetLayers examples, for later visual study. | partial |
| [Motion Graphics Skills](entries/motion-graphics-skills.md) | reference | resources, ai, animation, workflow | 15 motion/video skills with brand memory; reach scoped for promo video. | researched |
| [Motion polish checklist](entries/motion-polish-checklist.md) | checklist | animation, critique, ai-design | Ten named motion fixes that make agent-built UI feel smooth, not busy. | mapped |
| [Motion Primitives](entries/motion-primitives.md) | reference | resources, components, react, animation | Reusable animated component resource for React interface work. | partial |
| [Motion typography effect collection](entries/motion-text-effect-reference.md) | reference | resources, typography, animation, motion-design | Twenty caption-listed type treatments, with browser adaptations kept separate from motion-video claims. | partial |
| [Motion](entries/motion.md) | reference | resources, animation | Motion animation library plus official AI Kit; free skill/MCP reach scoped, Motion+ noise. | researched |
| [Motionographer](entries/motionographer.md) | reference | resources, motion-reference, inspiration, animation, video | Long-running editorial publication on motion design craft, interviews and featured work. | researched |
| [MotionSites.ai](entries/motionsites.md) | reference | resources, ai, animation, hero, design-tools, inspiration | Motion-first site and section prompt gallery including video backgrounds. | researched |
| [Redundant visual and audio feedback](entries/multimodal-feedback.md) | pattern | forms, password, feedback | Match optional sound to an on-screen event. | mapped |
| [Native form submission](entries/native-form-submission.md) | pattern | frontend, quality, forms, accessibility | Keep Enter submission and form semantics intact. | mapped |
| [Nested scroll zoom](entries/nested-scroll-zoom.md) | pattern | animation, scroll, zoom, storytelling | Move through nested section scenes by zooming inward. | mapped |
| [Neumorphic inbox study](entries/neumorphic-inbox-reference.md) | reference | resources, design-reference, instagram, microinteraction, neumorphism, email | Twelve inbox-control examples sharing raised and inset soft surfaces. | mapped |
| [Next-card peek](entries/next-card-peek.md) | pattern | carousel, navigation, affordance, layout | Leave part of the next item visible to suggest more horizontal content. | mapped |
| [NLUX](entries/nlux.md) | reference | resources, components, react, ai, chat | Single-component conversational UI (AiChat) with adapters for any LLM backend; React and vanilla core, no Vue package. | researched |
| [Noon AI](entries/noon-ai.md) | reference | resources, website-reference, ai, homepage, product-demos | AI-product reference for stepwise workflow and integration storytelling. | mapped |
| [NORTHWALL — architecture site reference](entries/northwall-architecture-reference.md) | reference | resources, design-reference, hero, composition, ai | Dusk glass-and-stone house with white-on-photo sans headline and stats, distributed as a GetLayers rebuild prompt. | mapped |
| [Offer terms beside the action](entries/offer-terms-near-action.md) | pattern | commerce, promotion, content, hierarchy | Make eligibility and expiry readable at the point of accepting an offer. | mapped |
| [OGL](entries/ogl.md) | reference | resources, 3d | Named graphics library in the observed resource list. | partial |
| [oil-ui](entries/oil-ui.md) | reference | resources, ai, workflow, components | Direction-comparison design skill; know it, young project. | researched |
| [on.design](entries/on-design.md) | reference | resources, inspiration | Named inspiration resource for later identity and suitability review. | partial |
| [One Page Love](entries/one-page-love.md) | reference | resources, inspiration, landing-page, ai | One-page site/section gallery with free agent MCP; reach for landing work. | researched |
| [OpenDesign](entries/open-design.md) | reference | resources | Local-first open-source design agent app; know it, young and high-churn. | researched |
| [OpenUI (Thesys)](entries/openui.md) | reference | resources, ai, chat, vue, react, components | Generative-UI standard/runtime: the model streams OpenUI Lang and registered components render progressively, incl. Vue. | researched |
| [Optical alignment](entries/optical-alignment.md) | principle | alignment, branding, icons | Balance shapes by perceived weight, not only boxes. | partial |
| [Optimistic interface update](entries/optimistic-ui.md) | pattern | loading, feedback, ux, commerce | Reflect a reversible change immediately while server confirmation is pending. | mapped |
| [Explicit optional-field labels](entries/optional-field-labels.md) | pattern | forms, content, ux | Make optional form inputs recognizable before users fill them. | mapped |
| [Orbit gallery](entries/orbit-gallery.md) | pattern | gallery, animation, composition, scroll | Arrange a gallery around an orbital composition. | partial |
| [OrbUI](entries/orbui.md) | reference | resources, components, animation, react, ai, chat | Animated React components for AI/voice/agent interfaces — chat, streaming, reasoning and presence orbs. | researched |
| [Origin-aware popover](entries/origin-aware-popover.md) | pattern | animation, microinteraction, navigation, popover | Open a panel from its triggering control. | mapped |
| [OriginKit](entries/originkit.md) | reference | resources, components, react, animation, ai, design-tools | Animated React/Framer component catalogue with tune-before-copy editors, CLI and MCP delivery. | researched |
| [Overlay navigation drawer](entries/overlay-drawer.md) | pattern | navigation, sidebar | Place navigation over the current page. | mapped |
| [Ovia AI Engine — 3D landing study](entries/ovia-ai-engine-design.md) | reference | resources, design-reference, dribbble, ai, landing-page, 3d, animation | AI-engine landing reference presented as a 3D animation study. | mapped |
| [p5.js](entries/p5-js.md) | reference | resources, graphics | Named creative-coding library in the resource list. | partial |
| [Page-drop navigation](entries/page-drop-navigation.md) | pattern | animation, navigation, menus, layout | Current page drops down while other pages appear above it, as a stack of page surfaces. | mapped |
| [Page Flows](entries/page-flows.md) | reference | resources, inspiration, ux, user-flows | User-journey reference resource for studying flows in context. | partial |
| [Page slide transition](entries/page-slide-transition.md) | pattern | animation, transition, navigation | The next page slides in from the side over or beside the current one. | mapped |
| [Pagination controls](entries/pagination-controls.md) | pattern | navigation, pagination, search | Expose the current page and routes through a bounded result set. | mapped |
| [Paper Animation](entries/paper-animation.md) | reference | resources, motion-reference | Named motion-reference resource for later identity and suitability review. | partial |
| [Parallax layers](entries/parallax-layers.md) | pattern | animation, scroll, depth | Separate visual depth through relative layer movement. | partial |
| [Paranoid — 3D landing study](entries/paranoid-design.md) | reference | resources, design-reference, dribbble, landing-page, 3d, animation | Named landing-page reference for later motion inspection. | mapped |
| [Park UI](entries/park-ui.md) | reference | resources, components, design-systems | Ark UI and Panda CSS component foundation for custom design systems. | researched |
| [Pointer-responsive particle portrait](entries/particle-portrait.md) | pattern | animation, pointer, particles, images | Represent a portrait as a field of responsive points. | mapped |
| [Readable suggested passwords](entries/password-chunking.md) | pattern | forms, password, feedback | Group a displayed suggestion for easier scanning. | mapped |
| [Early password progress feedback](entries/password-progress.md) | pattern | forms, password, feedback | Acknowledge useful progress without premature errors. | mapped |
| [Password requirements before entry](entries/password-requirements-upfront.md) | pattern | forms, password, validation, content | Expose password requirements before users encounter validation failures. | mapped |
| [Continuous password reveal](entries/password-reveal-continuity.md) | pattern | forms, password, feedback, animation | Maintain spatial continuity when revealing characters. | mapped |
| [Password-to-OTP handoff](entries/password-to-otp-handoff.md) | pattern | animation, forms, authentication, continuity | Carry visual continuity from password entry into code verification. | mapped |
| [Pattern-path input](entries/pattern-unlock.md) | pattern | touch, input, gestures | Connect a sequence of visible points as a gesture input. | mapped |
| [Payment-platform hero — Outcrowd](entries/payment-platform-hero.md) | reference | resources, design-reference, dribbble, fintech, payments, hero | Payment-platform hero study for message and action hierarchy. | mapped |
| [Peak chart study](entries/peak-chart-reference.md) | reference | resources, design-reference, instagram, charts, dashboard, dark-ui | Two dark metric cards use blue/green edge glows, a curving line and a highlighted point above large numeric values. | mapped |
| [Perceived responsiveness](entries/perceived-responsiveness.md) | principle | ux, interaction-design | Acknowledge input quickly and explain longer work. | mapped |
| [Performance-fix prompt pattern](entries/performance-fix-prompt.md) | principle | performance, frontend, quality, ai, workflow | A structured prompt that makes an agent measure first, fix images/code/API caching, and report before/after numbers without changing design. | mapped |
| [Persistent booking action](entries/persistent-booking-action.md) | pattern | commerce, search, layout, sticky, conversion | Keep context and booking controls within reach. | mapped |
| [Physics-driven headline](entries/physics-headline.md) | pattern | animation, typography, physics, pointer | Let decorative letter shapes fall, collide and respond to playful input. | mapped |
| [Pill-to-menu morph](entries/pill-menu-morph.md) | pattern | animation, navigation, menus | Transform compact pill navigation into a menu. | mapped |
| [Pinned story heading](entries/pinned-story-heading.md) | pattern | animation, scroll, typography, storytelling | Keep a section heading in view while its related narrative progresses. | mapped |
| [PixiJS](entries/pixi-js.md) | reference | resources, graphics | Named graphics library in the observed resource list. | partial |
| [Planes](entries/planes.md) | reference | resources, components, react, animation | Animated React, Tailwind and Motion components for product and marketing UI. | researched |
| [Portals — 3D landing study](entries/portals-design.md) | reference | resources, design-reference, dribbble, fintech, landing-page, 3d, animation | Landing study with an asset-transformation metaphor. | mapped |
| [Postel's Law](entries/postels-law.md) | principle | ux, psychology, forms | Be liberal in what you accept, conservative in what you send. | mapped |
| [Posts](entries/posts.md) | reference | resources, inspiration | Named inspiration resource for later identity and suitability review. | partial |
| [Prefill known inputs](entries/prefill-known-inputs.md) | pattern | forms, input, ux | Reduce repeated entry by supplying relevant values users can inspect and correct. | mapped |
| [Prima Booking — 3D landing study](entries/prima-booking-design.md) | reference | resources, design-reference, dribbble, booking, landing-page, 3d, animation | Booking landing reference presented as a 3D animation study. | mapped |
| [Primary action hierarchy](entries/primary-action-hierarchy.md) | principle | branding, homepage, critique | Make the next important action easy to identify. | mapped |
| [Privacy-aware character response](entries/privacy-aware-character.md) | pattern | forms, password, feedback, animation | Have a decorative character look away on reveal. | mapped |
| [Product-specific imagery](entries/product-specific-imagery.md) | principle | branding, homepage, critique | Show a real use case instead of an arbitrary mockup. | mapped |
| [Progress ring to checkbox morph](entries/progress-ring-to-checkbox.md) | pattern | animation, microinteraction, loading, confirmation, feedback | A progress ring completes, then morphs into a checkbox that draws its checkmark. | mapped |
| [Progressive image placeholder](entries/progressive-image-placeholder.md) | pattern | images, loading, performance | Display a low-detail image preview until the full asset arrives. | mapped |
| [Edit an earlier prompt](entries/prompt-edit.md) | pattern | ai, chat, editing, recovery | Let users revise a submitted prompt with understandable effects on subsequent output. | mapped |
| [Reviewable prompt improvement](entries/prompt-enhancement.md) | pattern | ai, input, editing, suggestions | Offer a proposed prompt rewrite for the user to review. | mapped |
| [prompt-kit](entries/prompt-kit.md) | reference | resources, components, react, ai, chat, shadcn | Nineteen free MIT copy-in React pieces for AI chat and prompt apps, built on shadcn/ui. | researched |
| [Prompt Motion](entries/prompt-motion.md) | reference | resources, ai, animation, motion-reference, inspiration, video | Gallery pairing AI motion-graphics videos with the prompt or skill that produced each (probable identification). | partial |
| [Prompt suggestion chips](entries/prompt-suggestions.md) | pattern | ai, input, suggestions, onboarding | Offer editable starting points for a question or task. | mapped |
| [Proximity and grouping](entries/proximity-grouping.md) | principle | layout, spacing, settings, information-architecture | Keep related elements closer than separate groups. | mapped |
| [Pull-to-refresh feedback](entries/pull-to-refresh.md) | pattern | touch, loading, gestures, animation | Connect a downward pull to refresh readiness and loading state. | mapped |
| [Push navigation drawer](entries/push-drawer.md) | pattern | navigation, sidebar | Shift the page to make room for navigation. | mapped |
| [Raycast](entries/raycast.md) | reference | resources, website-reference, productivity, homepage, keyboard | Productivity-product reference for keyboard-led product storytelling. | mapped |
| [React Activity Calendar](entries/react-activity-calendar.md) | reference | resources, react, charts, dashboard | GitHub-style contribution heatmap for React; know it. | researched |
| [React Bits](entries/react-bits.md) | reference | resources, react, components, animation | Customizable animated React components and backgrounds with source variants. | researched |
| [React Three Fiber](entries/react-three-fiber.md) | reference | resources, 3d, react | Named React 3D renderer in the resource list. | partial |
| [Compact reaction picker](entries/reaction-picker.md) | pattern | feedback, menus, microinteraction | Expand a compact response control into a small reaction choice. | mapped |
| [Pointer-reactive type repulsion](entries/reactive-type-repulsion.md) | pattern | animation, pointer, typography | Displace letters near the pointer and let them settle back. | mapped |
| [Read-aloud control](entries/read-aloud-control.md) | pattern | ai, voice, content, accessibility | Play response audio with clear playback control. | mapped |
| [Readable toast lifetime](entries/readable-toast-lifetime.md) | pattern | frontend, quality, notifications, accessibility | Keep transient messages available while being read. | mapped |
| [Realtime Colors](entries/realtime-colors.md) | reference | resources, design-tools, color, typography | Preview color and typography choices on a sample website. | researched |
| [Rebrand Gallery](entries/rebrand-gallery.md) | reference | resources, inspiration, branding | Curated library of rebrands and brand identities: reveal films, identity grids and in-use shots. | researched |
| [Receipt printing feedback](entries/receipt-print-feedback.md) | pattern | payments, feedback, animation, components | Transition confirmed payment into a readable receipt through a physical printing metaphor. | researched |
| [Recent](entries/recent.md) | reference | resources, inspiration, web-design | Curated design inspiration feed that takes the place of Godly. | researched |
| [Recoverable request errors](entries/recoverable-errors.md) | pattern | frontend, quality, errors | Explain failed work and offer a next step. | mapped |
| [Reduced-motion alternative](entries/reduced-motion-alternative.md) | principle | animation, interaction-design, accessibility | Preserve interaction meaning while reducing nonessential movement. | mapped |
| [Refactoring UI](entries/refactoring-ui.md) | reference | resources, design-tools, education | Paid book and video course on layout, hierarchy, color and depth judgement by Wathan and Schoger. | researched |
| [Refero Styles](entries/refero-styles.md) | reference | resources, website-reference, design-systems, design-tools, documentation | Measured, role-annotated design systems extracted from shipped product sites, exportable as DESIGN.md. | researched |
| [Refero](entries/refero.md) | reference | resources, inspiration, ux, design-tools | Design research library of real product screens, user flows and visual styles. | researched |
| [Repeat-purchase shortcut](entries/repeat-purchase-shortcut.md) | pattern | search, ux, commerce | Make known purchases easy to repeat. | mapped |
| [Resend](entries/resend.md) | reference | resources, website-reference, homepage, developer-tools, product-demos | Developer-product reference for technical messaging and demonstrations. | mapped |
| [Response feedback controls](entries/response-feedback.md) | pattern | ai, chat, feedback | Attach positive or negative feedback to a specific generated result. | mapped |
| [Responsive 3D hero recomposition](entries/responsive-3d-recomposition.md) | pattern | hero, 3d, animation, layout, mobile, responsive | Recompose a 3D scene, copy and interaction for different viewport proportions. | mapped |
| [Readable mobile data tables](entries/responsive-data-tables.md) | pattern | tables, responsive, content, accessibility | Preserve table context when a wide comparison reaches a narrow screen. | mapped |
| [ReUI](entries/reui.md) | reference | resources, components, react, data-display, dashboard | shadcn-compatible components and blocks for data-heavy application interfaces. | researched |
| [Reveal navigation drawer](entries/reveal-drawer.md) | pattern | navigation, sidebar | Expose navigation from beneath the page. | mapped |
| [RGB text glitch](entries/rgb-text-glitch.md) | pattern | animation, typography | Use a brief channel-separated disturbance as a typographic accent. | mapped |
| [Rive](entries/rive.md) | reference | resources, animation | Named interactive animation tool in the resource list. | partial |
| [Rolling number display](entries/rolling-numbers.md) | pattern | animation, microinteraction, css, numbers | Roll digit columns to a new numeric value. | mapped |
| [Rope and pendulum physics](entries/rope-pendulum-physics.md) | pattern | animation, physics, pointer | Elements hang, swing and settle under simulated rope/pendulum physics. | mapped |
| [Rotating letter reveal](entries/rotating-letter-reveal.md) | pattern | animation, typography | Rotate character shapes into a readable settled word. | mapped |
| [Elastic boundary feedback](entries/rubber-band-boundary.md) | pattern | animation, touch, feedback, gestures | Signal a movement limit through a small reversible stretch. | mapped |
| [Runlayer](entries/runlayer.md) | reference | resources, website-reference, homepage, ai, product-demos | AI-platform reference for product navigation and workflow storytelling. | mapped |
| [SaaS Landing Page](entries/saas-landing-page.md) | reference | resources, inspiration, landing-page, conversion | SaaS page-type galleries with font/palette/stack metadata; reach narrowly. | researched |
| [SaaSFrame](entries/saasframe.md) | reference | resources, inspiration, saas, dashboard, ux | SaaS website and product-screen reference library. | researched |
| [Savee](entries/savee.md) | reference | resources, inspiration, design-tools, ai, color | Curated visual-inspiration boards with colour search and a paid MCP/API bridge for agents. | researched |
| [Scannable product attributes](entries/scannable-attributes.md) | pattern | commerce, search, layout | Present comparable details in concise groups. | mapped |
| [Scattered collage](entries/scattered-collage.md) | pattern | layout, composition | Compose a cluster of deliberately offset content pieces. | mapped |
| [Screenshot to Code](entries/screenshot-to-code.md) | reference | resources, ai, design-tools, react, vue | AI-assisted image or mockup to front-end source conversion. | researched |
| [Scroll-built card stack](entries/scroll-card-stack.md) | pattern | animation, scroll, cards, layout | Present successive cards as a progressively overlapping vertical stack. | mapped |
| [Scroll-linked card zoom study](entries/scroll-card-zoom.md) | pattern | animation, scroll, cards, depth | Explore changing a card’s apparent scale and depth as a section progresses. | partial |
| [Scroll-linked horizontal text](entries/scroll-horizontal-text.md) | pattern | animation, scroll, typography | Move a text composition horizontally as part of a scrolling section. | mapped |
| [Scroll-driven product exploration](entries/scroll-product-exploration.md) | pattern | animation, scroll, 3d, product-presentation, hero | Reveal product views as the page scroll progresses. | partial |
| [Scroll-scrubbed video](entries/scroll-scrub-video.md) | pattern | animation, scroll, video | Video playback position is bound to scroll, so scrolling plays and reverses it. | mapped |
| [Scroll-driven service-row expansion](entries/scroll-service-row-expansion.md) | pattern | animation, scroll, layout, services | Expand service rows along one axis as the visitor enters the section. | mapped |
| [Scroll Shaders](entries/scroll-shaders.md) | reference | resources, animation, 3d, hero, vue | Paid seamless-loop WebGL shader backgrounds and UI components as React, vanilla HTML, MP4 or stills. | researched |
| [Scrolltide](entries/scrolltide.md) | reference | resources, animation, 3d, design-tools, react, inspiration | Catalog of cinematic templates, animated components, shader backgrounds and UI screens. | researched |
| [Search drop navigation](entries/search-menu-drop.md) | pattern | animation, navigation, menus | Open a search panel from the header area. | partial |
| [Search history and suggestions](entries/search-suggestions.md) | pattern | search, ux | Offer useful paths before a complete query. | mapped |
| [Typo-tolerant search](entries/search-typo-tolerance.md) | pattern | search, ux | Help users recover from small query mistakes. | mapped |
| [Secondary motion](entries/secondary-action.md) | principle | ux, interaction-design, animation | Support the main action with a small subordinate response. | mapped |
| [Section colour shift on scroll](entries/section-colour-shift.md) | pattern | animation, scroll, color, layout | Page background colour transitions as each section enters the viewport. | mapped |
| [SEED — golden-hour meadow editorial reference](entries/seed-meadow-reference.md) | reference | resources, design-reference, hero, typography, composition, ai | Golden-hour meadow editorial site with serif headline over a thin grid, distributed as a GetLayers rebuild prompt. | mapped |
| [Ask about selected content](entries/selection-ask.md) | pattern | ai, selection, content, menus | Start a contextual question from a selected passage. | mapped |
| [Selective visual salience](entries/selective-salience.md) | principle | hierarchy, attention, ux | Give an important item distinctive emphasis within its immediate context. | mapped |
| [Semantic design tokens](entries/semantic-design-tokens.md) | principle | design-systems, tokens, theme, documentation | Map repeatable visual decisions to meaningful roles instead of scattered raw values. | researched |
| [Material with a purpose](entries/semantic-materiality.md) | pattern | forms, password, feedback, visual-style, material, navigation | Use visual textures to explain a concept. | mapped |
| [Separate destructive actions](entries/separate-destructive-actions.md) | pattern | settings, ux | Keep destructive controls away from routine settings. | mapped |
| [Serial Position Effect](entries/serial-position-effect.md) | principle | ux, psychology, navigation | First and last items in a list are remembered best. | mapped |
| [Service-row hover and focus preview](entries/service-row-hover-preview.md) | pattern | animation, layout, services, pointer, interaction-design | Use an active service row to expose secondary imagery, description or a CTA. | mapped |
| [Services + testimonials two-in-one section](entries/services-testimonial-section.md) | pattern | animation, layout, content, conversion | Services and testimonials share one section, so social proof appears while visitors discover the offer. | mapped |
| [shadcn/ui](entries/shadcn-ui.md) | reference | resources, components, react, design-systems | Customizable component source and a registry-based code distribution platform. | researched |
| [shadcncraft](entries/shadcncraft.md) | reference | resources, components, react | 899 shadcn blocks + Figma parity; know, paid and React-only. | researched |
| [ShaderGradient](entries/shadergradient.md) | reference | resources, animation, 3d, hero, vue | Editor-designed animated 3D gradients exported as React or Vue component props. | researched |
| [Shaders](entries/shaders.md) | reference | resources, 3d | Named rendering technique family, not a UI library. | partial |
| [Shake-triggered undo](entries/shake-to-undo.md) | pattern | mobile, gestures, recovery | Offer an undo action through a device-shake gesture. | mapped |
| [Text wrapping around a shape](entries/shape-wrap-layout.md) | pattern | layout, typography, geometry | Flow text around a prominent visual shape. | mapped |
| [Shared content alignment](entries/shared-content-edge.md) | principle | layout, spacing | Align related content to a common edge. | mapped |
| [Shared-element transition](entries/shared-element-transition.md) | principle | animation, interaction-design | Preserve an item’s visual identity as it changes view. | mapped |
| [ShipX-labeled — scenic travel hero](entries/shipx-travel-hero.md) | reference | resources, design-reference, instagram, hero, travel, composition, dark-ui | Dark scenic hero with left-aligned copy, a tour preview and a circular image control. | mapped |
| [Shrinking headline into header](entries/shrinking-headline-header.md) | pattern | animation, scroll, typography, navigation, sticky | A large hero headline slides up and settles into the sticky menu as the page scrolls. | mapped |
| [Shrinking hero reveal](entries/shrinking-hero.md) | pattern | animation, hero, homepage, scroll | Hero that starts oversized/full-bleed and shrinks into its resting frame as the page settles or scrolls. | mapped |
| [Sideways scroll section](entries/sideways-scroll-section.md) | pattern | animation, scroll, layout | Vertical scrolling drives a horizontal pan across a wide section. | mapped |
| [Skeleton-to-content handoff](entries/skeleton-handoff.md) | pattern | animation, microinteraction, loading | Reveal loaded content through the loading shimmer. | mapped |
| [Skiper UI](entries/skiper-ui.md) | reference | resources, components, animation, shadcn | Skiper UI component-library reference for later evaluation. | mapped |
| [Skyline — property hero](entries/skyline-property-hero.md) | reference | resources, design-reference, instagram, hero, real-estate, layout, composition, typography | Warm real-estate hero organized around a tall capsule-shaped property photograph. | mapped |
| [Sleek](entries/sleek-design.md) | reference | resources, mobile, ai | AI mobile-screen designer; know now, one-shot free trial only if mobile starts. | researched |
| [Slide to confirm](entries/slide-to-confirm.md) | pattern | touch, confirmation, gestures, microinteraction | Require a deliberate slide to complete a consequential action. | mapped |
| [SmoothUI](entries/smooth-ui.md) | reference | resources, components, react, animation, shadcn | SmoothUI component-library reference for later evaluation. | researched |
| [Social preview image](entries/social-preview-image.md) | pattern | frontend, quality, sharing, metadata | Give shared links an intentional preview. | mapped |
| [SortUI](entries/sortui.md) | reference | resources, components, react | Restyled shadcn + paid sections; noise. | researched |
| [Consistent spacing scale](entries/spacing-scale.md) | principle | layout, spacing | Choose spacing from a shared small scale. | mapped |
| [Sparkly — course discovery hero](entries/sparkly-course-hero.md) | reference | resources, design-reference, instagram, hero, education, composition, color | Purple education hero combining a centered learner portrait with two small proof cards. | mapped |
| [Specific action labels](entries/specific-button-label.md) | principle | buttons, content, accessibility | Name the action and what it affects. | mapped |
| [Spell UI](entries/spell-ui.md) | reference | resources, components, react, animation | Copy-and-customize React components for expressive interfaces. | researched |
| [Spline](entries/spline.md) | reference | resources, 3d | Named 3D design tool in the observed resource list. | partial |
| [Split-flap display](entries/split-flap-display.md) | pattern | animation, typography | Use a segmented flap metaphor for changing content. | partial |
| [Spring accordion](entries/spring-accordion.md) | pattern | animation, disclosure, physics | Accordion panels open with spring physics — slight overshoot and settle instead of linear easing. | mapped |
| [Spring motion](entries/spring-motion.md) | principle | animation, interaction-design | Use a settling response appropriate to interactive movement. | mapped |
| [Sprite Stacking (ply2d)](entries/sprite-stacking.md) | reference | resources, animation, ai, frontend | Fake-3D rotatable pixel objects from stacked PNG layers, with a zero-WebGL canvas renderer. | researched |
| [Squash and stretch](entries/squash-stretch.md) | principle | ux, interaction-design, animation | Express impact or movement with brief deformation. | mapped |
| [Staggered reveal](entries/staggered-reveal.md) | pattern | animation, lists, hierarchy, scroll, typography | Offset related item entrances to establish a readable sequence. | mapped |
| [Stage the visual focus](entries/staging-focus.md) | principle | ux, interaction-design, animation | Direct attention to one important event. | mapped |
| [Stat-card testimonial](entries/stat-card-testimonial.md) | pattern | animation, layout, content, conversion | Each testimonial paired with one big outcome number showing what was achieved for that client. | mapped |
| [State shape morph](entries/state-shape-morph.md) | principle | animation, interaction-design | Carry a recognizable shape into its next interface state. | mapped |
| [Sticky-header anchor offset](entries/sticky-anchor-offset.md) | pattern | frontend, quality | Keep anchored headings visible below fixed navigation. | mapped |
| [Stitch Skills](entries/stitch-skills.md) | reference | resources | Named skill collection; canonical project unresolved. | partial |
| [Stop and regenerate controls](entries/stop-regenerate.md) | pattern | ai, chat, control, recovery | Let users interrupt generation and deliberately request an alternative. | mapped |
| [StoryBrand homepage structure](entries/storybrand-homepage.md) | framework | content, homepage, conversion | Frame the customer goal and a clear route to it. | mapped |
| [Streak milestone feedback](entries/streak-feedback.md) | pattern | feedback, gamification, animation | Acknowledge continued activity with a compact streak indicator. | mapped |
| [Streaming response caret](entries/streaming-caret.md) | pattern | ai, chat, streaming, feedback | Mark where an incrementally arriving response currently ends. | mapped |
| [Stretch type page transition](entries/stretch-type-transition.md) | pattern | animation, page-transition, typography | Headline type stretches to cover the screen during a page change. | mapped |
| [STRIDE — blue finance site reference](entries/stride-finance-reference.md) | reference | resources, design-reference, fintech, dark-ui, hero, ai | Blue finance site with glowing neuron/starburst visual and stat row, distributed as a GetLayers rebuild prompt. | mapped |
| [Studio Ardē](entries/studio-arde.md) | reference | resources, website-reference, agency, portfolio, branding | Branding-studio reference for positioning and portfolio presentation. | mapped |
| [Submission pending state](entries/submission-pending-state.md) | pattern | frontend, quality, forms, buttons | Make an in-flight action visibly non-repeatable. | mapped |
| [Success states catalog](entries/success-states-catalog.md) | checklist | feedback, microinteraction, animation | 16 named success states; match celebration size to the win. | mapped |
| [Swipe-revealed row actions](entries/swipe-actions.md) | pattern | animation, microinteraction, touch, lists | Slide a row to uncover its available actions. | mapped |
| [Symbol state animation](entries/symbol-state-animation.md) | pattern | animation, icons, feedback, microinteraction | Use brief icon motion to emphasize an event or state change. | mapped |
| [Tactile UI](entries/tactile-ui.md) | reference | resources, components, animation, vue, visual-style | Hardware-skeuomorphic interface objects (knobs, odometers, gauges, switches) in framework-agnostic vanilla JS/CSS. | researched |
| [Taste Skill](entries/taste-skill.md) | reference | resources | Named design skill; canonical project unresolved. | partial |
| [Measured text contrast](entries/text-contrast.md) | principle | accessibility, color, typography | Measure foreground/background contrast instead of guessing. | researched |
| [Scramble-to-text reveal](entries/text-decode.md) | pattern | animation, microinteraction | Resolve temporary character noise into readable text. | mapped |
| [Text effects catalog](entries/text-effects-catalog.md) | checklist | animation, typography, microinteraction | 36 named text effects, 24 legible; Arabic shaping warning applies. | partial |
| [Animated text fill](entries/text-fill-reveal.md) | pattern | animation, typography | Reveal a fill inside text while preserving the glyph shape. | mapped |
| [Animated marker emphasis](entries/text-marker-emphasis.md) | pattern | animation, typography | Draw a marker-like highlight behind a selected word. | mapped |
| [Video inside headline text](entries/text-mask-video.md) | pattern | animation, typography, hero, video | Headline letters act as a window with video playing inside the glyphs. | mapped |
| [Theatre.js](entries/theatre-js.md) | reference | resources, animation | Named animation tool in the observed resource list. | partial |
| [Theme wipe from the toggle](entries/theme-origin-wipe.md) | pattern | animation, microinteraction, theme | Spread a theme change outward from its switch. | mapped |
| [Three.js](entries/three-js.md) | reference | resources, 3d | Named 3D tool in the observed resource list. | partial |
| [Tile-grid navigation](entries/tile-grid-navigation.md) | pattern | animation, navigation, menus | The caption presents category tiles as a menu option for many destinations. | mapped |
| [Pointer tilt card](entries/tilt-card-pointer.md) | pattern | animation, pointer, cards, hover | A card leans in 3D toward the pointer with layered parallax. | mapped |
| [Tilted grid hero study](entries/tilted-grid-hero-reference.md) | reference | resources, design-reference, instagram, hero, gallery, depth | A small heading sits above a row of media cards presented with a shallow perspective bend. | mapped |
| [Tilted-stack testimonial](entries/tilted-stack-testimonial.md) | pattern | animation, layout, content, conversion | Testimonials stack in at slightly different angles over a background image. | mapped |
| [TitanGate Equity](entries/titangate-equity.md) | reference | resources, website-reference, branding, homepage, positioning | Investment-brand website reference for positioning and narrative structure. | mapped |
| [Expandable notification stack](entries/toast-stack.md) | pattern | animation, microinteraction | Compress notifications into a stack that can expand. | mapped |
| [Squashing toggle](entries/toggle-squash.md) | pattern | animation, microinteraction | Stretch a moving switch thumb, then restore its shape. | mapped |
| [Tool execution chip](entries/tool-call-chip.md) | pattern | ai, workflow, status, feedback | Represent a tool invocation as a compact inspectable event. | mapped |
| [Torn-paper transition](entries/torn-paper-transition.md) | pattern | animation, transition, visual-style | Sections meet at a torn-paper edge that separates to reveal the next. | mapped |
| [Comfortable hit areas](entries/touch-target-sizing.md) | principle | layout, spacing, accessibility, touch | Make controls easier to activate without enlarging icons. | mapped |
| [Animated text tracking](entries/tracking-text-animation.md) | pattern | animation, typography | Change letter spacing as a brief typographic accent. | mapped |
| [Transitions.dev](entries/transitions-dev.md) | reference | resources, components, animation, transition, ai, design-tools | UI-motion library, component builder and agent-workflow reference. | mapped |
| [Tremor](entries/tremor.md) | reference | resources, react, dashboard, charts, components | React dashboard components/blocks, maintenance-mode post-Vercel; know it. | researched |
| [Triloe — services composition](entries/triloe-services-composition.md) | reference | resources, design-reference, instagram, services, agency, layout, composition | Service introduction with a central image, offset metric cards and a compact service list. | mapped |
| [Triloe — testimonial composition](entries/triloe-testimonial-composition.md) | reference | resources, design-reference, instagram, testimonials, social-proof, agency, layout | Testimonial section with an asymmetric heading row and a large rounded human photograph. | mapped |
| [Truthful availability indicators](entries/truthful-availability.md) | pattern | commerce, conversion, content, ux | Make actual remaining capacity or time visible when relevant to the booking decision. | mapped |
| [tweakcn](entries/tweakcn.md) | reference | resources, design-tools, design-systems | Visual shadcn theme editor exporting CSS variables; reach for token prototyping. | researched |
| [Twelve UI styles comparison](entries/twelve-ui-styles-reference.md) | reference | resources, visual-style, components | A comparative skin study using a repeated component set. | partial |
| [Two-layer contact and ambient shadow](entries/two-layer-shadow.md) | pattern | ux, composition, dark-ui, quality | Ground a card with a tight contact shadow plus a wide soft ambient layer in low-opacity black, not one even halo. | mapped |
| [Two-level sidebar](entries/two-level-sidebar.md) | pattern | navigation, sidebar | Separate primary sections from secondary destinations. | mapped |
| [Deliberate type scale](entries/type-scale.md) | principle | typography, hierarchy, layout | Use a small, purposeful vocabulary of text sizes. | mapped |
| [Typescale tool](entries/typescale-tool.md) | reference | resources, design-tools, typography | Typography-scale editor and CSS handoff resource. | mapped |
| [Typewriter text reveal](entries/typewriter-reveal.md) | pattern | animation, typography | Reveal a static message progressively by character. | mapped |
| [Typing presence indicator](entries/typing-indicator.md) | pattern | chat, feedback, animation | Show that a participant is composing without implying delivery. | mapped |
| [uberdesigner](entries/uberdesigner.md) | reference | resources, ai, design-tools, hero, 3d, workflow | Finished website templates delivered as agent prompt, Vite+React project and Figma file via MCP. | researched |
| [UI UX Pro Max](entries/ui-ux-pro-max.md) | reference | resources, ai, design-tools, design-systems, workflow | MIT agent skill generating design systems from searchable style/palette/type catalogues, with documented RTL tagging. | researched |
| [UIUXAadi tonal palette references](entries/uiuxaadi-tonal-palettes.md) | reference | resources, color, palette | Ten six-swatch color ramps for palette exploration. | mapped |
| [Underwater type-repel hero](entries/underwater-type-repel.md) | pattern | animation, hero, typography, 3d | Oversized type warps and repels around a product image with watery distortion. | mapped |
| [Recoverable action with undo](entries/undo-window.md) | pattern | recovery, feedback, destructive-actions | Complete a reversible action while offering a clear recovery route. | mapped |
| [Unorouter — brand-motion experiment](entries/unorouter-design.md) | reference | resources, design-reference, dribbble, branding, hero, animation | Hero and brand-animation exploration around an unused logo. | mapped |
| [Unovis](entries/unovis.md) | reference | resources, charts, dashboard, vue | Modular Vue/React data-viz framework; reach scoped for Vue dashboards. | researched |
| [Unslop](entries/unslop.md) | reference | resources, critique, ai-design | Named repository for AI-interface design review, plus a frame-mapped 20-rule unslop checklist. | mapped |
| [unstill](entries/unstill.md) | reference | resources, components, react, animation | Motion component resource named for browser-based customization. | partial |
| [Untitled UI](entries/untitled-ui.md) | reference | resources, components, react, design-systems, figma | React and Figma resources for coordinated design and implementation. | researched |
| [userinterface.wiki](entries/userinterface-wiki.md) | reference | resources, animation, interaction-design | Motion and interface reading reference. | partial |
| [Validation timing](entries/validation-timing.md) | pattern | frontend, quality, forms | Show errors at useful moments and re-check corrections. | mapped |
| [Vanta.js](entries/vanta-js.md) | reference | resources, animation, 3d, hero, frontend, vue | Plug-and-play animated 3D canvas backgrounds for any HTML element, via three.js or p5.js. | researched |
| [Velocity slider study](entries/velocity-slider-study.md) | reference | resources, animation, sliders, pointer | A named slider variation whose speed-dependent behavior needs inspection. | partial |
| [Velocity-based drag tilt](entries/velocity-tilt.md) | pattern | animation, microinteraction | Tilt a dragged item according to movement speed. | mapped |
| [Veluno — skincare campaign hero](entries/veluno-skincare-hero.md) | reference | resources, design-reference, instagram, hero, commerce, fashion, product-presentation, composition | Photo-led beauty hero with a centered product bottle and floating benefit annotations. | mapped |
| [Veluno — luxury watch hero](entries/veluno-watch-hero.md) | reference | resources, design-reference, instagram, hero, commerce, product-presentation, layout | Split commerce hero pairing restrained product copy with a large rounded watch image. | mapped |
| [Vercel agent skills](entries/vercel-agent-skills.md) | reference | resources, ai, react, page-transition | Vercel Labs agent-skills collection; only react-view-transitions earns a scoped reach for Marlo. | researched |
| [vgpu](entries/vgpu.md) | reference | resources, 3d, shaders, webgpu, design-tools, ai | TypeScript/WebGPU resource for shaders and cross-runtime GPU rendering. | researched |
| [Visible removable filters](entries/visible-filter-chips.md) | pattern | search, ux | Expose the filters currently shaping results. | mapped |
| [Visible keyboard focus](entries/visible-keyboard-focus.md) | principle | accessibility, keyboard, focus | Keep the keyboard’s current interaction target visually identifiable. | mapped |
| [Visible search context](entries/visible-search-context.md) | pattern | commerce, search, layout | Keep trip parameters visible beside results. | mapped |
| [Visualize](entries/visualize.md) | reference | resources, ai, 3d, documentation | Agent skill producing standalone offline interactive 3D/2D explainers with guided steps and optional narration. | researched |
| [Voice capture control](entries/voice-capture-control.md) | pattern | voice, input, feedback, animation, ai | Make listening, recording and dictation states understandable. | mapped |
| [Warp carousel study](entries/warp-carousel-reference.md) | reference | resources, design-reference, instagram, carousel, animation, distortion | A central rectangular card is flanked by side cards visibly bent or distorted away from it. | mapped |
| [Watermelon UI](entries/watermelon-ui.md) | reference | resources, components, react, animation, dashboard, landing-page | Free copy-paste React components, blocks, dashboards and templates via a shadcn-compatible registry. | researched |
| [Wave-like type motion](entries/wave-type-motion.md) | pattern | animation, typography | Offset text fragments into a flowing wave. | mapped |
| [Web app patterns](entries/web-app-patterns.md) | checklist | layout, dashboard, saas | Nine named web-app patterns mapped to atlas entries and gaps. | mapped |
| [WebGL](entries/webgl.md) | reference | resources, 3d | Named browser graphics technology, not a UI library. | partial |
| [WebGPU Showcase](entries/webgpu-showcase.md) | reference | resources, 3d, animation, inspiration | Curated WebGL/WebGPU projects, libraries and experiments filed by technique, for judging what the browser can do now. | researched |
| [Website additions checklist](entries/website-additions-checklist.md) | principle | frontend, quality, workflow, ai | 18 verified table-stakes additions agent-built sites omit unless named, mapped to atlas entries. | mapped |
| [Wensity UI](entries/wensity-ui.md) | reference | resources, react, components, design-tools, ai | React/Next copy-source component library with primitives, blocks, templates and paid agent design skills. | researched |
| [Winzy — Egypt travel hero](entries/winzy-egypt-hero.md) | reference | resources, design-reference, instagram, hero, travel, typography, composition, dark-ui | Destination hero layering a pyramid photograph over oversized place typography. | mapped |
| [Wonderlist](entries/wonderlist.md) | reference | resources, build | Named build resource for later identity and suitability review. | partial |
| [WorkOS AuthKit](entries/workos-authkit.md) | reference | resources, website-reference, authentication, forms, product-demos | Authentication-product reference for sign-in screens and product presentation. | mapped |
| [Zoom-out grid on scroll](entries/zoom-out-grid-scroll.md) | pattern | animation, scroll, layout | A full-bleed image zooms out into a grid cell as scrolling continues. | mapped |
| [Zoom-and-shake type accent](entries/zoom-shake-type.md) | pattern | animation, typography | Emphasize a short title with a scale-and-shake accent. | mapped |
