---
name: Harmonic Resonance
colors:
  surface: '#f8f9fa'
  surface-dim: '#d9dadb'
  surface-bright: '#f8f9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f5'
  surface-container: '#edeeef'
  surface-container-high: '#e7e8e9'
  surface-container-highest: '#e1e3e4'
  on-surface: '#191c1d'
  on-surface-variant: '#4b4451'
  inverse-surface: '#2e3132'
  inverse-on-surface: '#f0f1f2'
  outline: '#7c7482'
  outline-variant: '#cdc3d2'
  surface-tint: '#7448a9'
  primary: '#522587'
  on-primary: '#ffffff'
  primary-container: '#6b3fa0'
  on-primary-container: '#ddbfff'
  inverse-primary: '#dab9ff'
  secondary: '#625c6b'
  on-secondary: '#ffffff'
  secondary-container: '#e8dff1'
  on-secondary-container: '#686271'
  tertiary: '#731a47'
  on-tertiary: '#ffffff'
  tertiary-container: '#91335f'
  on-tertiary-container: '#ffb7d1'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#eedbff'
  primary-fixed-dim: '#dab9ff'
  on-primary-fixed: '#2a0053'
  on-primary-fixed-variant: '#5b2f90'
  secondary-fixed: '#e8dff1'
  secondary-fixed-dim: '#ccc3d5'
  on-secondary-fixed: '#1e1926'
  on-secondary-fixed-variant: '#4a4453'
  tertiary-fixed: '#ffd9e4'
  tertiary-fixed-dim: '#ffb0cd'
  on-tertiary-fixed: '#3e0021'
  on-tertiary-fixed-variant: '#7e234f'
  background: '#f8f9fa'
  on-background: '#191c1d'
  surface-variant: '#e1e3e4'
typography:
  display-lg:
    fontFamily: Manrope
    fontSize: 57px
    fontWeight: '700'
    lineHeight: 64px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-md:
    fontFamily: Manrope
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
  title-lg:
    fontFamily: Manrope
    fontSize: 22px
    fontWeight: '500'
    lineHeight: 28px
  title-md:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '500'
    lineHeight: 24px
    letterSpacing: 0.15px
  body-lg:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: 0.5px
  body-md:
    fontFamily: Manrope
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
    letterSpacing: 0.25px
  label-lg:
    fontFamily: Manrope
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: Manrope
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.5px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
The design system is anchored in the concept of "Visual Silence," providing a serene environment for musical exploration. The brand personality is sophisticated, rhythmic, and meditative, aiming to evoke the feeling of a high-end listening room. 

The aesthetic direction follows a **Corporate / Modern** style with **Minimalist** sensibilities. It prioritizes content (the music) by using expansive whitespace and a restrained color palette. The UI recedes to allow album art and audio metadata to take center stage, while subtle rhythmic animations and soft transitions mirror the tempo of the user's experience.

## Colors
The palette is built on a foundation of "Deep Violet" (#6B3FA0), used intentionally for primary actions and active states to signal creative depth. 

- **Primary:** Deep Violet for brand identity and critical touchpoints.
- **Surface:** White (#FFFFFF) serves as the base layer, while Grey-50 (#F9FAFB) provides subtle distinction for container backgrounds.
- **Secondary/On-Surface:** A soft lavender-grey (#E9E0F2) is used for tonal containment.
- **Text:** High-contrast neutral (#111827) for headlines and a softer grey (#4B5563) for secondary metadata.

## Typography
This design system utilizes **Manrope** for its balance of geometric precision and humanist warmth, closely mimicking the clarity of SF Pro. 

Headlines should use tighter letter-spacing to feel "composed," while body text maintains standard tracking for legibility. For musical metadata (e.g., track durations or technical specs), use the `label-sm` style with increased letter-spacing to create an airy, technical feel. All weights above 500 should be used sparingly to maintain the calm aesthetic.

## Layout & Spacing
The layout follows a **Fluid Grid** model with a consistent 8px base unit. In desktop environments, a 12-column grid is utilized with 24px gutters.

The spacing rhythm emphasizes "breathing room." Content groups should be separated by `2xl` (48px) increments to prevent visual clutter. Negative space is treated as a design element, mirroring the rests and silences in a musical composition.

## Elevation & Depth
In accordance with Material Design 3 principles, the design system uses **Tonal Layers** and **Ambient Shadows** to communicate hierarchy. 

Surfaces at higher elevations (like player controls or menus) use extremely diffused, low-opacity shadows with a slight violet tint (#6B3FA0 at 4% opacity) rather than pure black. This creates a softer, "glow" effect. Surface-container tiers are achieved by layering White over Grey-50, using subtle 1px inner borders (#E5E7EB) to define edges without adding visual weight.

## Shapes
The shape language is defined by a **Rounded** philosophy (0.5rem base radius). This softens the interface, making it feel more approachable and organic.

- **Standard Containers:** 0.5rem (8px).
- **Large Cards & Modals:** 1rem (16px).
- **Player Controls & Action Bubbles:** 1.5rem (24px) or full pill-shape.
- **Album Art:** Maintain a consistent 0.5rem radius to align with the UI system.

## Components
- **Buttons:** Primary buttons use a solid #6B3FA0 fill with white text. Secondary buttons use the tonal violet-tinted surface (#E9E0F2) with primary-colored text.
- **Chips:** Used for genres or moods; these should be pill-shaped with a 1px Grey-200 border and no shadow.
- **Lists:** Track listings use a high-density layout with subtle dividers. The "Active" state for a track should use a soft violet background tint.
- **Input Fields:** Use the "Filled" variant from MD3 with a Grey-50 background and a 2px bottom stroke that expands from the center when focused.
- **Cards:** Elevate on hover using a soft ambient shadow; avoid heavy borders.
- **Icons:** Use thin-stroke (2pt) icons. Incorporate music-specific metaphors: use a waveform for volume, a metronome for settings, and a vinyl disc for "Library."
- **Audio Visualizer:** A signature component using varying opacities of the primary violet color to represent frequency bands.