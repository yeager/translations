# Godot Swedish terminology

Project glossary used with the FOSS term bank, Swedish TM, Hunspell-sv, `l10n-lint` and `svlang`. General FOSS suggestions are contextual; API identifiers and Godot UI labels take precedence in this project.

| English / source form | Swedish target | Usage note / evidence |
|---|---|---|
| Animation | animering | FOSS term bank canonical term; use `animation` only in identifiers and fixed UI names. |
| asset (game/content asset) | tillgång | Use for game-content assets such as models, textures, and audio. Keep `resurs` for Godot `Resource` objects and resource files; translate the UI feature `Asset Store` as `Tillgångsbutik` where it names the editor tab. |
| Input Method Editor (IME) | inmatningsmetodredigerare (IME) | Popup associated with an input method; the Wikipedia link stays unchanged. |
| title bar | namnlist | Established in the existing Godot Class Reference catalog. |
| taskbar / Dock | aktivitetsfält / Dock | Use `Dock` for the macOS UI area. |
| native window | systemfönster | Distinguish an operating-system window from an embedded window. |
| virtual pixel | virtuell bildpunkt | Pixel unit used in virtualized/scaled window content. |
| space switching | växling mellan arbetsytor | Desktop/workspace feature. |
| window tiling | fönsterplacering sida vid sida | Window management feature. |
| style box / StyleBox | stilruta / `StyleBox` | Translate the generic style box in prose; preserve the Godot class identifier. |
| HMD | HMD | Keep the established acronym; inflect with a colon, e.g. `HMD:t` (singular definite) and `HMD:er` (plural). |
| refresh rate | uppdateringsfrekvens | Screen/display refresh rate. |
| reference space / reference space type | referensutrymme / referensutrymmestyp | WebXR spatial reference frame and its type; preserve identifiers such as `XRReferenceSpaceType`. |
| target ray / target ray mode | riktstråle / riktstrålens läge | WebXR ray used for gaze, screen, and tracked-pointer targeting. |
| HDR output | HDR-utdata | Preserve the HDR acronym. |
| WebXR session | WebXR-session | Keep WebXR unchanged and hyphenate the Swedish compound. |
| tile identifier | rutidentifierare | Use `ruta` for a tile; avoid `rutt` (“route”) in compounds about tiles. |
| Animation Player | animationsspelare | Established Godot prose term; class identifier remains `[AnimationPlayer]`. |
| Animation track | animeringsspår | Preserve exact track names and code paths. |
| blend space | blandningsrymd | Godot catalog usage; differs from the general FOSS term-bank suggestion `toningsrymd`. |
| blend point | blandningspunkt | Godot catalog usage. |
| blend shape | blendform / blendformer | Use these compounds in prose; preserve fixed editor label `Blend Shape` where it is a UI string. |
| cross-fade | övertoning | Godot TM and existing class-reference usage; general FOSS suggestion `övergång` is less specific here. |
| interpolation | interpolering | FOSS term-bank suggestion, also established in Godot strings. |
| input port | ingångsport | FOSS term-bank canonical term. |
| Call Method track | Anropa metod-spår / spår av typen ”Anropa metod” | Follow the Godot editor label `Call Method Track...` → `Anropa metod-spår…`; do not leave the UI label in English in prose. |
| area light | områdesljus | Exact Swedish TM match. |
| mesh | nät | FOSS term-bank canonical term for prose. Keep API type `[Mesh]` and product identifiers unchanged. |
| Array / array | `Array` / array | Keep the Godot type identifier unchanged. In ordinary prose use `array`; do not use general FOSS `matris`, which is misleading for this container. |
| Dictionary | `Dictionary` in API names; ordbok in prose | Keep the Godot type identifier unchanged; translate the generic data structure as “ordbok”. |
| typed array / untyped array / packed array | typad array / otypad array / packad array | Keep `Array` and packed-array class identifiers unchanged. |
| binary search | binärsökning | Established algorithm name; preserve the linked destination. |
| random seed | slumptalsfrö | Use for the engine-wide random seed. |
| root motion | rotförflyttning | Use in explanatory prose; keep identifiers unchanged. |
| occlusion culling | ocklusionseliminering | Established Godot catalog term. |
| contact shadow | kontaktskugga / kontaktskuggor | Existing Godot documentation terminology. |
| screen space | skärmutrymme | FOSS term-bank and existing Godot documentation usage. |
| particle trail | partikelspår | Existing Godot documentation terminology; keep `Trail3D` as an identifier. |
| particle attractor | partikelattraktor | Godot particle-system term; use for attractor nodes in prose. |
| particle mesh | partikelnät | Follow `mesh` → `nät` for particle geometry; preserve API identifiers. |
| vertex color | hörnfärg | Use `hörnfärg` and inflect normally (`hörnfärger`) in Godot graphics prose. |
| collision layer / mask | kollisionslager / kollisionsmask | Existing Godot documentation terminology. |
| stretch mode | sträckläge | Match the existing localized Godot property label. |
| renderer | renderare | Existing Godot documentation usage. |
| distortion | distorsion | Swedish TM and FOSS terminology usage; keep distortion mode identifiers unchanged. |
| equalizer | equalizer | Reviewed Tenacity/Zrythm FOSS terminology; pluralize in Swedish prose as needed. |
| band-pass filter | bandpassfilter | Use in audio-filter descriptions. |
| notch filter | notchfilter | Reviewed Tenacity FOSS terminology; retain the established compound. |
| all-pass filter | allpassfilter | Audio-filter compound, retained as an established technical term in Godot audio descriptions. |
| phaser | phaser | Retain the established audio effect name in Godot prose and UI. |
| chroma key / chroma keying | färgnyckling | Swedish TM is mixed; use the established Swedish video term in explanatory prose. |
| key color | nyckelfärg | Color removed by the chroma-key effect. |
| shader | shader | Retain Godot rendering terminology; API names and code remain unchanged. |
| uniform variable | uniformvariabel | Shader parameter exposed to scripts. |
| fade amount | uttoningsgrad | Godot chroma-key example control. |
| pickup range | färgurvalets intervall | Color-distance range in the chroma-key example. |
| Cubemap | kubkarta | FOSS term-bank canonical term; keep the Godot resource identifier `Cubemap` unchanged. |
| texture array | texturarray | Existing Godot Class Reference usage; distinguish from the generic `Array` container. |
| texture atlas | texturatlas | Graphics term for an image grouping multiple textures. |
| mipmap(s) | mipmap(s) | Retain Godot rendering terminology and the editor label `Mipmaps`. |
| lossless compression | förlustfri komprimering | Match the Godot documentation label `Förlustfri` and exact Swedish TM. |
| lossy compression | komprimering med förlust | Match exact Swedish TM usage; mode label in prose may be `Med förlust`. |
| VRAM compression | VRAM-komprimering | Translate the generic technique; preserve fixed mode names such as `VRAM Compressed`. |
| process frame | bearbetningstillfälle / bearbetningsbildruta | Use the natural form for the sentence; do not calque `process` as an English noun. |
| time seek / TimeSeek node | tidsförflyttning / TimeSeek-nod | Keep the Godot node identifier; translate the operation in explanatory prose. |
| transition node | övergångsnod | Godot animation graph node; retain the class identifier in references. |
| Call Method | anropsmetod | General FOSS suggestion; when naming the Godot editor track, use the UI label above. |

## Tool-derived decisions

- Exact FOSS term-bank and TM lookups: `Animation` → `Animering`, `Blend Space` → `Toningsrymd`, `Call Method` → `Anropsmetod`, `Cross-fade` → `Övergång`, `Interpolation` → `Interpolering`, `input port` → `ingångsport`, and `mesh` → `nät`.
- Godot-specific exceptions were checked against `properties-sv.po`, `editor-sv.po`, the live class-reference PO, and exact TM matches. In particular, Godot uses `blandningsrymd` in existing reference strings, `övertoning` for animation fades, and `Anropa metod` for the editor track label.
- The general TM entries are suggestions, not automatic replacements; confirm every occurrence in context and preserve code, markup, names and case.

| audio stream | ljudström | Godot audio resource used for sound effects, music, and streamed playback. |
| audio sample / sample playback | ljudsampling / uppspelning som ljudsampling | Distinguish the audio data/playback mode from a code sample. |
| audio driver | ljuddrivrutin | The operating-system/backend component that handles audio input or output. |
| Doppler effect | Dopplereffekt | Godot audio listener terminology; retain the linked destination and API identifiers. |
| audio clip | ljudklipp | A clip used as a segment in an interactive audio stream. |
| filler clip | utfyllnadsklipp | Intermediate audio clip used between a source and destination clip. |
| transition table | övergångstabell | Stores transition rules for interactive music playback. |
| buffer underrun | buffertunderflöde | Audio playback skips when the buffer lacks data. |
| panning / stereo panning | panorering / stereopanorering | Audio placement across output channels; preserve fixed API identifiers. |
| Doppler tracking | Doppler-spårning | Tracking listener movement for Doppler simulation. |
| azimuth angle | azimutvinkel | Angle relative to the listener in audio panning. |
| random pitch variation | slumpmässig tonhöjdsvariation | Variation in the pitch of randomized audio streams. |
| probability weight | sannolikhetsvikt | Weight used to determine the chance of selecting a stream. |
| in sync | i synk / synkroniserat | Use `synkroniserad` for the adjective when describing streams. |
| back buffer | bakbuffert | Buffered copy of screen content used by rendering shaders. |
| screen texture | textur för skärmläsning | Godot screen texture used by shaders; keep `hint_screen_texture` unchanged. |
| screen-reading shader | shader för att läsa av skärmen | Rendering shader that samples the screen texture. |
| anisotropy | anisotropi | Material rendering property; distinguish from anisotropic texture filtering. |
| bent normal map | normalmapp med böjda normaler | Used for indirect lighting and specular occlusion. |
| alpha antialiasing | kantutjämning för alfakanalen | Edge smoothing method for transparency. |
| vertex data | hörndata | Geometry data at mesh vertices; use `hörnfärg` for vertex color. |
| vertex grow | hörnförstoring | Material option that expands mesh vertices along their normals to form outlines. |
| face weighted normals | ytviktade normaler | Normal weighting method used when baking a bent normal map. |
| frustum mode | frustumlåge | Camera projection mode; preserve code identifiers. |
| subsurface scattering | underytespridning | Rendering effect that simulates light entering, scattering within, and exiting a surface. |
| viewport | visningsområde | Keep API class `Viewport` unchanged; use this term in general prose. |
| heightmap | höjdkarta | Texture encoding height values. |
| mipmap level | mipmap-nivå | Level in a texture's mipmap chain. |
| depth prepass | djupförpass | Early depth rendering pass for opaque geometry. |
| anisotropic filtering | anisotropisk filtrering | Texture filtering for surfaces viewed at a shallow angle. |
| alpha blending | alpha-blandning | Blend based on the alpha channel. |
| multiple scattering | multipelspridning | Rendering technique used for more accurate light reflection. |
| flipbook animation | blädderboksanimering | Particle animation using frames from a sprite sheet. |
| billboard rendering | billboardvisning | Camera-facing rendering mode for particles and objects. |
| shear / sheared basis | skjuvning / skjuvad bas | Linear algebra and 3D transform terminology. |
| orthogonal | ortogonal | Axes at right angles to each other. |
| orthonormal | ortonormal | Both orthogonal and normalized. |
| conformal basis | konform bas | Orthogonal basis with equal-length axes. |
| column-major / row-major | kolumnvis / radvis ordning | Matrix storage/display ordering. |
| quaternion | kvaternion | Godot 3D rotation type; retain API class `Quaternion`. |
| determinant | determinant | Matrix property used to test invertibility and scale. |
| invertible matrix | inverterbar matris | Matrix with a defined inverse. |
| Euler angle | Euler-vinkel | Rotation angle around an axis; retain API type and member names. |
| pitch / yaw / roll (Euler angles) | lutning / girning / rullning | Rotation around X, Y, and Z axes respectively in Godot's Euler-angle convention. |
| inspector panel | egenskapspanel | Godot editor panel that displays and edits object properties. |
| spherical-linear interpolation (slerp) | sfärisk linjär interpolering | Interpolation between rotations on a sphere. |
| colinear vectors | kollineära vektorer | Vectors that lie on the same line. |
| bitmap | bitmapp | Binary image representation used by the Image API. |
| blit / blit call | bildöverföring / bildöverföringsanrop | Copying image data between drawable textures. |
| joint (2D skeleton) | led | Node that connects a 2D skeleton to other nodes. |
| bone (skeleton) | ben | Joint in a 2D or 3D skeleton hierarchy. |
| rest pose | vilopos | Default pose to which a skeleton bone can be reset. |
| bone angle / bone length | benvinkel / benlängd | 2D skeleton bone properties. |
| gizmo (editor) | gizmo | Editor visual handle showing a node's orientation or transform. |
| bone skin scaling | skalning för benskinning | Skinning scale applied to skeleton bones. |
| twist (skeleton) | vridning | Rotation around a bone's longitudinal axis. |
| twist interpolation | vridningsinterpolering | Smoothly distributes bone twist across parent bones. |
| boolean / boolean value | boolesk / booleskt värde | Godot's built-in `bool` type and values. |
| short-circuit evaluation | kortslutningsutvärdering | Logical evaluation skips conditions that cannot affect the result. |
| bone pose | benpos | Current or rest transform of a skeleton bone; `benposen` in definite form. |
| joint segment | ledsegment | Segment between skeleton joints; `ledsegmenten` in definite plural. |
| rest pose | vilopos | Default pose of a skeleton bone; `viloposen` in definite form. |
| text alignment | textjustering | Alignment of text within a control. |
| bounding rectangle | avgränsningsrektangel | Rectangle defining a control's available area. |
| line breaking | radbrytning | Algorithmic breaking of text into lines. |
| text shaping | textformning | Conversion of text into positioned glyphs for display. |
| autowrap | automatisk radbrytning | Automatic wrapping of text to fit a control. |
| stylebox margin | stilrutemarginal | Margin defined by a Godot style box. |
| multitouch | multitouch | Multiple simultaneous touch inputs. |

| color luminance | färgluminans | Luminance used to describe perceived color brightness; Godot's `Color.get_luminance` expects linear-encoded values. |
| colorimetry transformation | färgimetriomvandling | Transformation used in color measurement and color-space calculations. |
| color primaries | färgprimärer | Red, green, and blue reference primaries defining a color space. |
| linear encoding | linjär kodning | Encoding used for physically correct lighting and color calculations. |
| nonlinear sRGB transfer function | icke-linjär sRGB-överföringsfunktion | Transfer function used by standard sRGB-encoded color values. |
| OKHSL lightness / saturation / hue | ljushet / mättnad / nyans i OKHSL | Components of Godot's OKHSL representation; retain `OKHSL` unchanged. |

| color palette | färgpalett | Collection of colors stored in a Godot `ColorPalette` resource. |
| color picker | färgväljare | UI control for choosing or modifying colors; Godot class remains `ColorPicker`. |
| eyedropper / color sampler | pipett / färgprovtagare | Tool for sampling a color from the screen or canvas. |
| color swatch | färgprov | Small preview of a color in a UI control. |
| intensity slider | intensitetsreglage | Slider that adjusts color intensity in the ColorPicker. |
| focus visual effect | fokuseffekt | Visual cue showing keyboard/controller focus on a picker part. |

| surface (Mesh) | yta | Renderable mesh surface containing vertex and optional index arrays. |
| vertex array / index array | vertexarray / indexarray | Mesh data structures; retain API identifiers such as `Mesh.ARRAY_VERTEX`. |
| chorus effect | choruseffekt | Audio effect that layers pitch-modulated copies of a signal. |
| compressor | kompressor | Audio effect that reduces level above a threshold. |
| distortion effect | distorsionseffekt | Nonlinear audio effect that changes a waveform. |
| rendering pipeline | renderingspipeline | Ordered stages used to render a Viewport. |
| depth pre-pass | djupförpass | Early depth-rendering pass used by the compositor. |
| roughness buffer | råhetsbuffert | Rendering buffer containing material roughness data. |

| cubemap | cubemap | Godot environment texture; retain API class `Cubemap`. |
| lossless / lossy compression | förlustfri komprimering / komprimering med förlust | Texture compression modes. |
| VRAM compressed | VRAM-komprimerad | Texture data compressed for graphics memory. |
| concave collision shape | konkav kollisionsform | Hollow polygon mesh shape used for static collision. |
| convex decomposition | konvex uppdelning | Approximation of a concave shape using multiple convex shapes. |
| ball-and-socket joint | kulled | Physics joint allowing rotation around multiple axes. |

| configuration file | konfigurationsfil | Godot INI-style `ConfigFile`; keep the API class name `ConfigFile`. |
| section / key | avsnitt / nyckel | INI-style configuration file structure. |
| accessibility landmark navigation | landmärkesnavigering | Screen-reader navigation between labelled UI regions. |
| focus | fokus | Keyboard/controller focus state for a UI control. |
| input event | indatahändelse | UI or gameplay event propagated through the scene tree. |
| drop position | släpposition | Position where drag-and-drop data is released. |

| drag-and-drop data | dra-och-släpp-data | Data transferred by dragging between controls. |
| drop data | släppdata | Data delivered to a control at the end of a drag operation. |
| cursor shape | pekarform | Shape of the mouse pointer over a control. |
| tooltip | hjälptext | Contextual text shown when hovering over a control. |
| screen reader | skärmläsare | Assistive technology that reads interface content aloud. |

| theme override | temaåsidosättning | Local value that takes precedence over a Theme resource item. |
| tooltip | hjälptext | Contextual information shown for a UI control. |
| popup panel | popup-panel | Window/panel used for transient UI content; Godot class remains `PopupPanel`. |
| focus neighbor | fokusgranne | Control used for keyboard/controller focus navigation. |
| pivot offset | pivotförskjutning | Offset from the control's pivot point, expressed in pixels. |

| global screen coordinates | globala skärmkoordinater | Screen position including the window's offset. |
| theme color override | temafärgsåsidosättning | Local replacement for a color item in a Theme. |
| focused control | kontroll med fokus | UI control receiving keyboard/controller input. |
| hidden focus | dolt fokus | Focus state that is intentionally not displayed visually. |

| UI sound | ljud i användargränssnittet | Sound played for interface interactions. |
| callable | anropbart objekt | Callable function or method used as a callback. |
| drag preview | förhandsvisning vid dragning | Control shown while dragging data. |
| size cache | storlekscache | Cached minimum or maximum control size. |
| live region | aktiv region | UI region announced when it changes, even without current focus. |

| bounding rectangle | avgränsningsrektangel | Rectangle defining the area occupied by a Control. |
| minimum / maximum size | minsta / största storlek | Size constraints for UI controls and containers. |
| focus behavior | fokusbeteende | Recursive behavior controlling whether child controls can receive focus. |
| mouse behavior | musbeteende | Recursive behavior controlling whether child controls receive mouse input. |
| offset transform | förskjutningstransform | Optional visual transform applied to a Control's position, rotation, or scale. |
| pivot point | pivotpunkt | Point around which a control rotates or scales. |

| size flag | storleksflagga | Flag controlling how a Control is sized within a Container. |
| theme type variation | temavarianttyp | Theme type used to look up Control theme items. |
| translation context | översättningskontext | Context used to disambiguate a translatable string. |
| font oversampling | teckensnittsöversampling | Sampling setting used to improve font rendering at different scales. |
| MSDF font rendering | MSDF-teckensnittsrendering | Multichannel Signed Distance Field rendering for crisp scaled text. |

| mouse input | musinmatning | Mouse events received by a Control. |
| notification | meddelande | Godot node notification delivered to a Control. |
| reverse order | omvänd ordning | Order in which a notification is dispatched. |
| touch scrolling | pekrullning | Scrolling a ScrollContainer by dragging its content on a touch screen. |
| layout direction | layoutriktning | Left-to-right or right-to-left UI and text direction. |

| size flag stretch ratio | storleksflaggans utsträckningskvot | Relative weight used when a Container distributes extra space. |
| mouse filter | musfilter | Control setting that determines how mouse events are handled and propagated. |
| mouse event propagation | vidarebefordran av mushändelser | Bubbling of an input event through parent Controls. |
| expand direction | tillväxtriktning | Direction in which a Control grows or shrinks when resized. |

| left-to-right / right-to-left layout | layout från vänster till höger / från höger till vänster | Text and UI layout directions. |
| reference bone | referensben | Bone whose pose is copied or used in a constraint. |
| apply bone | målben | Bone receiving the constrained transform. |
| rest pose | vilopos | Default skeleton pose used as the relative transform baseline. |
| additive transform | additiv transform | Transform added to the target pose instead of replacing it. |
| remapping range | ommappningsintervall | Source or destination range used by a transform remap. |

| solid collision shape | fylld kollisionsform | Collision shape that detects objects fully inside its volume. |
| convex polygon | konvex polygon | Polygon whose internal angles are all below 180 degrees. |
| convex polyhedron | konvex polyeder | Convex 3D solid used for collision geometry. |
| bone constraint | benbegränsning | Constraint that copies/remaps transforms between skeleton bones. |
| axis inversion | axelinvertering | Inversion applied to a transform component or axis. |

| particle emitter | partikelemitter | Node that emits particles for a simulation. |
| particle lifetime | partikelns livstid | Time from emission until the particle expires. |
| unit curve | enhetskurva | Curve normalized to the unit interval for particle properties. |
| angular velocity | vinkelhastighet | Rate of change of particle rotation. |
| radial acceleration | radiell acceleration | Acceleration directed toward or away from an emission center. |
| particle draw order | partiklarnas ritordning | Order in which particle sprites are drawn. |

| fixed random seed | fast slumpfrö | Seed reused for repeatable particle simulations. |
| particle system timeline | partikelsystemets tidslinje | Time progression used when seeking or replaying particle simulation. |
| initial color ramp | startfärgsramp | Gradient applied to particle mesh vertex colors at emission. |
| tangential acceleration | tangentiell acceleration | Acceleration along a direction tangent to particle motion. |
| cryptographically secure random bytes | kryptografiskt säkra slumpmässiga bytevärden | Random byte values generated for cryptographic use. |
| self-signed certificate | självsignerat certifikat | X.509 certificate signed by its own key. |

| self-signed certificate | självsignerat certifikat | X.509 certificate signed by its own key. |
| manifold mesh | manifold-nät | Closed mesh without self-intersections or internal faces. |
| CSG (constructive solid geometry) | CSG (konstruktiv solid geometri) | Operations that combine shapes to create geometry. |
| bake static mesh | baka statiskt nät | Precompute CSG result into a static mesh resource. |
| tangent (mesh) | tangent | Per-vertex direction used with normal maps. |
| snapping (geometry) | snäppning | Alignment of points or geometry to a grid or constraint. |

| equirectangular projection | ekvirektangulär projektion | Projection used to convert a cubemap to a flat sky map. |
| cubemap template | cubemapmall | Image layout used to import a Cubemap resource. |
| skybox | skybox | Cubemap-based environment surrounding a 3D scene. |
| texture layer | texturlager | One of the six faces stored in a Cubemap. |

| cubemap array | cubemap-array | Array containing six-face cubemap textures for shader access. |
| vertical / horizontal import layout | lodrät / vågrät importlayout | Arrangement of cubemap array layers in an imported image. |
| compatibility renderer | kompatibilitetsrenderare | Godot renderer intended for broader graphics API support. |

| curve domain | kurvans definitionsmängd | X-axis interval over which a mathematical curve is defined. |
| unit curve | enhetskurva | Curve whose domain spans the unit interval from 0 to 1. |
| tangent angle | tangentvinkel | Angle of a curve tangent at a point. |
| minimum / maximum domain | minsta / största definitionsområdesvärde | Bound on the X-coordinate of curve points. |

| control point | kontrollpunkt | Point used to define a curve's shape, including Bézier handles. |
| up vector | uppvektor | Orientation vector used to determine a curve's 3D frame. |
| tilt angle | lutningsvinkel | Rotation around the path tangent at a Curve3D point. |
| CurveTexture | CurveTexture | Godot 1D texture representing one curve. Preserve API class name. |
| CurveXYZTexture | CurveXYZTexture | Godot 1D texture representing three curves in RGB channels. Preserve API class name. |

| spring joint | fjäderled | Joint that applies a spring-like force between physics bodies. |
| damping ratio | dämpningskvot | Damping amount used by a SpringJoint. |
| decal ORM texture | ORM-textur för dekal | Texture containing occlusion, roughness, and metallic values for a decal. |
| albedo texture | albedotextur | Base-color texture used by materials and decals. |
| decal filter | dekalfilter | Global filtering mode applied to Decal textures. |

| tonemapping | tonmappning | Mapping scene luminance to displayable output values. |
| glow effect | glödeffekt | Bloom-like rendering effect applied to bright scene values. |
| emission color | emissionsfärg | Color produced by a material's emission property. |
| global shader parameter | global shaderparameter | Project-wide shader uniform exposed through Godot's RenderingServer. |
| G-buffer | G-buffert | Geometry buffer holding deferred-rendering data such as normals and roughness. |
| wireframe | trådram | Mesh rendering mode that displays edges instead of filled surfaces. |
| overdraw | överritning | Repeated drawing of pixels that are later covered by other objects. |
| debanding | avbandning | Reduces visible color banding in rendered gradients. |
| bitmap font | bitmappat teckensnitt | Font whose glyph images are stored as bitmap data. |
| font hinting | hintning för teckensnitt | Font rasterization adjustments that align glyph edges to the pixel grid. |
| font ascent / descent | stighöjd / fallhöjd | Vertical font metrics above and below the baseline. |
| glyph | teckenglyf | A glyph in a font; use for Godot font-import documentation. |
| texel | texel | Texture element, including a sample in a baked lightmap. |
| VRAM uncompressed | VRAM-okomprimerad | Texture storage mode complementary to VRAM-komprimerad. |
| rate-distortion optimization (RDO) | optimering av bithastighet och distorsion (RDO) | Encoding optimization that trades bitrate against distortion. |
| vertex tangent | tangentvektor per hörn | Tangent vector stored for each mesh vertex. |
| kerning pair | kerningpar | Pair of glyphs whose spacing is adjusted by a font. |
