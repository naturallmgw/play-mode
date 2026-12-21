// The whole course: seven worlds of modules.
// Each module: [id, title, level, topics, what students build, lesson slug or null, C# modules behind it]
// Add a lesson by writing src/pages/lessons/<slug>.mdx and putting <slug> in the sixth field.
// The seventh field lists Key of C# module ids (see KOC below); lessons link to them as "The C# behind this".
export const LEVELS = {
  b: ['Easy', 'Beginner'],
  i: ['Normal', 'Intermediate'],
  a: ['Hard', 'Advanced'],
};

// The companion C# site, and the modules of it that Unity lessons point to.
export const KOC_URL = 'https://naturallmgw.github.io/key-of-csharp/';
// id: [title, lesson slug on Key of C# or null]
export const KOC = {
  f1: ['Your first C# program', 'hello'],
  f2: ['Variables and built-in types', 'variables-and-types'],
  f3: ['Operators and expressions', 'operators-and-expressions'],
  f4: ['Control flow', 'control-flow'],
  f5: ['Methods', 'methods'],
  f6: ['Strings and text', 'strings-and-text'],
  f7: ['Arrays and collections', 'arrays-and-collections'],
  f8: ['Exceptions and errors', 'exceptions'],
  f9: ['Files, input and output', 'files-and-io'],
  f10: ['Projects, packages and debugging', 'projects-and-debugging'],
  o1: ['Classes and objects', 'classes-and-objects'],
  o2: ['Properties and encapsulation', 'properties-and-encapsulation'],
  o3: ['Static members and namespaces', 'static-and-namespaces'],
  o4: ['Inheritance', 'inheritance'],
  o5: ['Interfaces and polymorphism', 'interfaces-and-polymorphism'],
  o6: ['Structs, enums and value types', 'structs-and-enums'],
  o7: ['Records and equality', 'records-and-equality'],
  o8: ['Generics', 'generics'],
  o9: ['Nullability', 'nullability'],
  o10: ['Pattern matching', 'pattern-matching'],
  a1: ['Delegates and lambdas', 'delegates-and-lambdas'],
  a2: ['Events', 'events'],
  a3: ['Iterators and IEnumerable', 'iterators'],
  a4: ['LINQ', 'linq'],
  a7: ['Resource management', 'resource-management'],
  a8: ['Async and await', 'async-await'],
  a9: ['Threads and parallelism', 'threads-and-parallelism'],
  a10: ['Spans and fast memory', 'spans-and-memory'],
  a11: ['Attributes and reflection', 'attributes-and-reflection'],
  a14: ['Testing', 'testing'],
  k3: ['Value types, reference types and boxing', 'value-reference'],
  k5: ['The garbage collector', 'garbage-collector'],
  u1: ['C# in Unity', 'unity-basics'],
  u2: ['Unity performance and memory', 'unity-performance'],
  u3: ['Coroutines and async in Unity', 'unity-coroutines-async'],
  u4: ['Jobs, Burst and ECS', 'jobs-burst-ecs'],
  u5: ['Web APIs with ASP.NET Core', 'aspnet-core-apis'],
};
export const kocHref = (id) => (KOC[id] && KOC[id][1] ? `${KOC_URL}lessons/${KOC[id][1]}/` : `${KOC_URL}#m-${id}`);

export const T = [
{id:'b',num:'1',name:'Basics',tag:'Start here',blurb:'Install Unity, find your way around the editor and write your first scripts. Every later world builds on these, so start here even if you have opened Unity before.',mods:[
['b1','Install Unity and create your first project','b','Unity Hub and the Unity 6 editor, choosing a version, templates and the Universal Render Pipeline, what is inside a project folder, the editor layout, saving scenes, version control with Git from day one','A tidy empty project with a ground, a player capsule, a script that moves it, and its first Git commit','new-project',['f1','f10']],
['b2','The editor: scenes, GameObjects and components','b','The Scene and Game views, Hierarchy and Inspector, GameObjects as empty containers, components as behaviour, parenting, tags and layers, the Project window and asset folders','A small room built from primitives, organised with parents and empties','editor-basics',['o1']],
['b3','Your first script: MonoBehaviour and the game loop','b','What a MonoBehaviour is, Awake, OnEnable, Start, Update, FixedUpdate and LateUpdate, the order Unity calls them in, serialized fields and the Inspector, GetComponent','A spinning, bobbing pickup whose speed you tune while the game runs','first-script',['u1','o1','o2','o4']],
['b4','Transforms, vectors and moving things','b','Position, rotation and scale, local vs world space, Vector3 maths, Time.deltaTime, Quaternions without fear, Lerp, MoveTowards and SmoothDamp','A moving platform and a door that slides open smoothly','transforms-and-movement',['o6','f3']],
['b5','Prefabs, instantiating and destroying','b','Prefabs and prefab variants, overrides, nested prefabs, Instantiate and Destroy, why spawning thousands of objects is slow, a first object pool','A coin spawner that drops coins you can pick up','prefabs',['o1','f7']],
['b6','Physics: Rigidbody, colliders and triggers','b','Rigidbody and its settings, collider shapes, OnCollisionEnter and OnTriggerEnter, physics materials, layers and the collision matrix, FixedUpdate and interpolation','A bowling alley with pins that fall and a score that counts them','physics',['o5']],
['b7','Input with the Input System','b','The Input System package, the project-wide InputSystem_Actions asset, actions, bindings and control schemes, reading values and button presses, gamepad and keyboard together, rebinding','One script that drives a ball with keyboard, mouse or gamepad','input-system',['a1','a2']],
['b8','Cameras and Cinemachine','b','The Camera component, perspective and orthographic, Cinemachine cameras, follow and look-at, orbital follow, priorities and blending, camera shake with impulses','A follow camera, an orbit camera and a cutscene camera that blend into each other','cameras-cinemachine',[]],
['b9','Materials, lighting and URP basics','b','Materials and shaders in URP, textures and normal maps, directional, point and spot lights, baked vs real-time light, shadows, the skybox, the URP asset','A small lit scene that looks good at night and by day','materials-lighting',[]],
['b10','Debugging and the Console','b','Reading errors and stack traces, Debug.Log and its friends, Debug.DrawRay and Gizmos, attaching Visual Studio or Rider and using breakpoints, the frame debugger','Find and fix five planted bugs in a small scene','debugging',['f8','f10']],
['b11','Coroutines, timers and async','b','Coroutines and yield instructions, starting and stopping them, timers without coroutines, async and await with Awaitable, cancelling work when an object is destroyed','A door that opens on a timer, a countdown and a level that loads in the background','coroutines-async',['a3','a8','u3']]]},

{id:'p',num:'2',name:'Player characters',tag:'Players',blurb:'Make a character that feels good to control: third person and first person, animation, jumping and crouching, interacting with the world and taking damage.',mods:[
['p1','Third-person character and its code','b','CharacterController, moving relative to the camera, turning smoothly toward movement, gravity, jumping and ground checks, a Cinemachine orbit camera, sprinting','A third-person player who runs, turns, jumps and is followed by an orbiting camera','third-person-character',['o6','f4','f3']],
['p2','First-person character and its code','b','A camera on the player\'s head, mouse and stick look with pitch limits, locking the cursor, walking, sprinting, jumping and crouching with a CharacterController, head bob','A first-person player who walks, sprints, crouches under a beam and jumps onto a box','first-person-character',['f2','o2']],
['p3','Movement animations and their code','b','Humanoid rigs and Mixamo, the Animator Controller, states and transitions, parameters, 1D and 2D blend trees, feeding speed from code with damping, jump and land states, animation events for footsteps','A character that blends idle, walk, run and strafe, and jumps and lands with the right animations','player-animations',['o6','a1']],
['p4','Jumping, crouching, sprinting and slopes','i','Coyote time and jump buffering, variable jump height, crouch with a ceiling check, slope limits and sliding, steps and stairs, moving platforms','A movement test course with stairs, ramps, a slide and a moving platform','movement-course',['f4']],
['p5','Physics-based movement with Rigidbody','i','Moving with forces vs setting velocity, ground detection with SphereCast, drag and friction, rotating a Rigidbody, when to choose Rigidbody over CharacterController','A ball-and-capsule player that can be knocked around by explosions','rigidbody-movement',['o6']],
['p6','Interaction: raycasts, doors and pickups','i','Raycasting from the camera, an IInteractable interface, prompts on screen, doors, switches, pickups and keys','A locked door that opens with a key you find and pick up','interaction',['o5','f7']],
['p7','Health, damage and death','i','A Health component, an IDamageable interface, invulnerability frames, events for damage and death, respawning and checkpoints','A player and crates that take damage, break and respawn','health-damage',['o5','a2']],
['p8','Root motion and Animation Rigging','a','When root motion is right, OnAnimatorMove, foot IK on uneven ground, look-at and aim constraints with the Animation Rigging package','A character whose feet sit on stairs and whose head follows the camera','root-motion-rigging',['a1']],
['p9','Joints, ragdolls and physics props','i','Hinge, spring, fixed and configurable joints, the Ragdoll Wizard, switching from animation to ragdoll on death, forces on hit, breakable joints','An enemy that collapses into a ragdoll when shot, a swinging door and a rope bridge','joints-ragdolls',['o5']]]},

{id:'c',num:'3',name:'Combat',tag:'Weapons',blurb:'Guns and fighting: holding a weapon properly, hitscan and projectile shooting, damage, recoil, ammo and switching, effects, and melee.',mods:[
['c1','Attaching guns to the character','i','Hand sockets on a humanoid rig, a weapon holder, grip offsets, first-person view models vs third-person world models, two-hand IK with Animation Rigging, aiming the upper body, swapping weapons','A character who holds a rifle with both hands, aims it and swaps to a pistol','attach-guns',['o4','o5','f7']],
['c2','A gun that shoots and deals damage','i','Hitscan with Physics.Raycast, fire rate and automatic fire, layers to ignore the shooter, an IDamageable interface, damage falloff, muzzle flash, tracers, impact effects, ammo and reload','A rifle that fires, reloads, leaves impacts and knocks down targets with health','gun-shooting',['o5','a1','f4']],
['c3','Projectiles, rockets and grenades','i','Projectile prefabs with Rigidbody, fast-moving bullets and continuous collision, explosions with OverlapSphere and AddExplosionForce, arcs and trajectory preview','A grenade with an aiming arc and an explosion that pushes crates','projectiles',['o6']],
['c4','Recoil, spread and aiming down sights','i','Spread cones and random directions, camera recoil and recovery, recoil patterns, aiming down sights by moving the view model, field of view zoom','A rifle whose spray pattern you can learn and control','recoil-aiming',['f3']],
['c5','Ammo, reload and weapon switching','i','Magazines and reserve ammo, reload timing and cancelling, a weapon inventory, scroll and number-key switching, ScriptableObject weapon data','Three weapons defined as data assets, switched with the scroll wheel','ammo-switching',['f7','o8']],
['c6','Hit effects: muzzle flash, impacts, decals and sound','i','Particle effects that pool themselves, impact effects per surface, decals, 3D sound, camera shake on hits, hit markers','A shooting range where wood, metal and concrete react differently','hit-effects',['f7']],
['c7','Melee combat','a','Attack animations with hit windows, overlap checks during a swing, combos with input buffering, blocking and stagger','A sword with a three-hit combo and a block','melee',['a1']]]},

{id:'a',num:'4',name:'AI and enemies',tag:'Enemies',blurb:'Opponents that think: navigation, senses, decision making, spawning waves and bosses.',mods:[
['a1','AI enemy that patrols, chases and shoots','i','Baking a NavMesh with AI Navigation, NavMeshAgent, a state machine with Patrol, Chase and Attack, sight with distance, angle and a line-of-sight raycast, turning to aim, shooting with inaccuracy, taking damage and dying','A guard who patrols, spots you, chases, takes cover distance and shoots back','ai-enemy',['f4','o6','o5']],
['a2','NavMesh in depth','i','NavMesh surfaces and agents, areas and costs, obstacles and carving, off-mesh links for jumps, agents of different sizes, avoidance','An enemy that takes the cheap path, jumps gaps and walks around moving crates','navmesh',[]],
['a3','Senses: sight, hearing and memory','i','View cones, hearing gunshots and footsteps through events, last known position, searching, alert levels shared between enemies','A stealth room where guards hear you, search and call for help','senses',['a2']],
['a4','State machines and behaviour trees','a','Enum state machines, state classes with Enter, Tick and Exit, hierarchical states, behaviour trees and Unity Behavior, choosing between them','The same enemy written three ways, and when each one is clearest','state-machines',['o4','o5','a1']],
['a5','Spawners and waves','i','Spawn points, wave definitions as data, pooling enemies, difficulty that grows, a round counter','A wave survival arena with ten waves','waves',['o8','f7']],
['a6','Boss fights','a','Phases, telegraphed attacks, weak points, health bars for bosses, cameras and music that change with the phase','A two-phase boss with a weak point','boss-fight',['a2']]]},

{id:'g',num:'5',name:'Game systems and UI',tag:'Systems',blurb:'Everything around the action: menus, settings, the HUD, scene loading, audio, saving, data and the managers that hold a game together.',mods:[
['g1','Main menu and its code','b','A menu scene, Canvas, buttons and TextMeshPro, wiring OnClick, loading the game scene, a settings panel with volume and sensitivity, saving settings with PlayerPrefs, quitting, keyboard and gamepad navigation','A main menu with Play, Settings and Quit that remembers your settings','main-menu',['a1','f5']],
['g2','Pause menu and settings','i','Time.timeScale and what it does not stop, pausing input and audio, a pause menu, graphics quality, resolution and full screen, key rebinding','A pause menu with a working settings screen','pause-menu',['f4']],
['g3','HUD: health bar, ammo counter, crosshair and minimap','i','Screen-space and world-space canvases, a health bar driven by events, an ammo counter, a dynamic crosshair, damage indicators, a minimap from a second camera','A full shooter HUD that updates itself from events','hud',['a2']],
['g4','Scene loading and loading screens','i','SceneManager, LoadSceneAsync and progress, additive scenes, objects that survive loading, a loading screen with tips','A loading screen with a real progress bar','scene-loading',['u3','a3']],
['g5','Audio: music, sound effects and the mixer','b','AudioSource and AudioClip, 2D and 3D sound, the Audio Mixer and exposed parameters, music that crossfades, random pitch for variety','Footsteps, gunshots and music, each with its own volume slider','audio',[]],
['g6','Saving and loading','i','What to save, JsonUtility and save files, where to keep them, versioning save data, autosave and checkpoints','A save system that remembers position, health and pickups','saving',['f9','o7']],
['g7','ScriptableObjects and an inventory','i','ScriptableObjects as data, item definitions, an inventory model separate from its UI, drag and drop slots, stacking','A grid inventory with stackable items','inventory',['o8','f7']],
['g8','Game managers and events','i','Singletons and their problems, a GameManager, events and UnityEvents, ScriptableObject event channels, keeping systems from knowing about each other','A score, a timer and a game-over screen that never reference each other','game-managers',['a2','o3']],
['g9','UI Toolkit','i','UXML and USS, UI Builder, binding data, when to choose UI Toolkit over uGUI','The main menu rebuilt in UI Toolkit','ui-toolkit',[]],
['g10','Dialogue and quests','a','Dialogue as data, branching choices, a quest log, conditions and rewards','An NPC who gives a quest and remembers what you said','dialogue-quests',['o8','a4']],
['g11','Addressables and localisation','i','Loading assets by address, async loading and releasing memory, groups and labels, the Localization package, string tables and smart strings, switching language at runtime','A level that loads its music and props on demand, and a menu in two languages','addressables-localisation',['a8','o8']],
['g12','Editor tools: custom Inspectors and windows','i','Attributes for the Inspector, property drawers, custom editors with SerializedObject, editor windows, Undo, gizmos and handles','A waypoint editor with handles in the Scene view and a level checklist window','editor-tools',['a11']]]},

{id:'w',num:'6',name:'Worlds and polish',tag:'Worlds',blurb:'Make it look, sound and feel finished: level building, lighting, effects, shaders, cutscenes, vehicles, 2D and mobile.',mods:[
['w1','Terrain and level design with ProBuilder','b','Terrain sculpting and painting, trees and grass, ProBuilder for blocking out levels, scale and sight lines, grey-boxing first','A grey-boxed level with a terrain outside it','level-design',[]],
['w2','Lighting, post-processing and atmosphere','i','Global illumination and light probes, reflection probes, fog, volumes and post-processing (bloom, colour grading, vignette), lighting for mood','The same level at noon and at dusk','lighting-post',[]],
['w3','Particles and VFX Graph','i','The Particle System\'s modules, sub-emitters, trails, VFX Graph for big effects, effects that clean up after themselves','Fire, smoke and sparks for a burning car','particles-vfx',[]],
['w4','Shader Graph','a','How shaders work, Shader Graph nodes, a dissolve effect, a hit flash, scrolling water, properties set from code','A dissolve effect when an enemy dies','shader-graph',[]],
['w5','Timeline and cutscenes','i','Timeline tracks, animation and activation tracks, Cinemachine shots, signals that call code, skipping a cutscene','An intro cutscene that hands over to the player','timeline-cutscenes',[]],
['w6','Vehicles: wheel colliders and a drivable car','a','WheelColliders and their friction curves, motor torque and braking, steering, centre of mass, a chase camera, drifting','A drivable car on a small track with a lap timer','vehicles',['o6']],
['w7','2D games: sprites, tilemaps and 2D physics','b','Sprites and the Sprite Editor, Tilemaps and rule tiles, Rigidbody2D and 2D colliders, a 2D character controller, 2D animation','A small 2D platformer level','2d-games',[]],
['w8','Mobile: touch controls and screen sizes','i','Touch input and on-screen sticks, safe areas and aspect ratios, performance on phones, building for Android','The third-person player made playable on a phone','mobile',[]],
['w9','Procedural generation','a','Seeds and repeatable randomness, Perlin noise terrain, generating meshes from code, room-and-corridor dungeons, placing props with rules','A dungeon generator with a seed and a noise terrain that builds itself','procedural-generation',['f7','o6']]]},

{id:'s',num:'7',name:'Ship it',tag:'Shipping',blurb:'Finish and release: make it fast, build it for each platform, publish it, add multiplayer, and put everything together in one complete level.',mods:[
['s1','Profiling and optimisation','a','The Profiler and the frame debugger, CPU vs GPU bound, garbage in Update, draw calls and batching, LODs and occlusion culling','Take a slow scene from 25 to 60 frames per second','profiling',['u2','k5']],
['s2','Building for PC, Android and the web','i','Build profiles, player settings, icons and splash screen, Android setup and APKs vs AABs, WebGL limits, development builds','One project built for Windows, Android and the web','building',[]],
['s3','Publishing on itch.io, Steam and Google Play','i','Store pages and screenshots, itch.io uploads with butler, Steamworks basics, the Google Play Console, ratings and versions','Your game live on itch.io','publishing',[]],
['s4','Multiplayer with Netcode for GameObjects','a','Server, host and client, NetworkObject and NetworkBehaviour, network variables and RPCs, who owns what, testing with several players on one computer','Two players shooting at targets together','multiplayer',['a8']],
['s5','Automated testing with the Unity Test Framework','i','Edit Mode and Play Mode tests, assembly definitions, NUnit asserts, testing MonoBehaviours, testing over several frames, running tests on every push','Tests that prove health, ammo and saving work, run with one click','testing',['a14']],
['s6','Capstone: a complete third-person shooter level','a','Everything together: player, animation, weapons, enemies, HUD, menus, audio, saving and a build you can share','A finished one-level shooter with a menu and an ending','capstone',['u1','u2','u3']]]},
];

export const ALL = T.flatMap((t) => t.mods.map((m) => ({ id: m[0], title: m[1], track: t.id, lesson: m[5] || null })));
