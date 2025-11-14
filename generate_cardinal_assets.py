import csv
import random
from itertools import product
from pathlib import Path
from typing import Tuple

from PIL import Image, ImageDraw

ASSET_ROOT = Path('cardinal_assets')
IMAGE_DIR = ASSET_ROOT / 'images'
CAPTIONS_PATH = ASSET_ROOT / 'captions.csv'

ASSET_ROOT.mkdir(exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

random.seed(4201)

SCENE_DESCRIPTIONS = [
    "Dawn glow ignites a maple grove where a male cardinal lifts off a mossy perch.",
    "Late winter light scatters across snow while a crimson silhouette surveys the yard.",
    "Rain-polished cedar rails gleam beneath a vigilant cardinal pair.",
    "Fog unravels above wetland reeds as a scarlet crest breaks the gray horizon.",
    "Sunset embers trace the outline of a female cardinal guarding her nesting cedar.",
    "Riverbank willows rustle while a juvenile cardinal practices short flights.",
    "Urban community garden beds host a cardinal gleaning seeds beside kale fronds.",
    "Backyard feeders restock at noon as a bonded pair exchanges soft contact calls.",
    "Prairie grasses bow in spring wind while a cardinal balances on a seed head.",
    "First snow dusts oak limbs framing a bright red sentinel.",
    "Golden hour filters through pine needles around a foraging female cardinal.",
    "Summer storm clouds part to reveal a drenched cardinal shaking dry on a lilac branch.",
    "Saguaro shadows stretch long while an out-of-range sighting documents climate shifts.",
    "Community park hedges hide a secretive fledgling awaiting its parents' return.",
    "Neighborhood rain garden overflows with coneflowers as a cardinal collects insects.",
    "Research banding station releases a cardinal that rockets toward ripening dogwoods.",
    "Fallen leaves swirl around a molting male redressing his brilliant feathers.",
    "Blue jay alarms quiet down, letting a cautious female cardinal resume nest repairs.",
    "Volunteer-restored meadow hums with insects, supporting a cardinal's protein-rich diet.",
    "Snow melt pools under spruce roots where a cardinal pauses to drink.",
    "Budding redbuds shimmer while a male cardinal practices territorial countersinging.",
    "Suburban fence lines offer cover for a cardinal escorting recently fledged young.",
    "City rooftop gardens provide habitat where a cardinal enjoys serviceberry fruit.",
    "Prairie restoration plots host cardinals capturing grasshoppers for nestlings.",
    "Quiet cemetery groves shelter a long-term cardinal territory documented by volunteers.",
    "Community science observers log a cardinal sprinting toward newly hung feeders.",
    "Storm-cleared light reveals a cardinal perched above emergent cattails.",
    "Native shrub hedgerow supports a cardinal caching sunflower seeds for lean days.",
    "Morning frost sparkles as a cardinal excavates hidden seeds beneath leaf litter.",
    "Wetland boardwalks echo with chips from a cardinal alerting its mate.",
    "Pollinator garden signage approves as a cardinal spreads beautyberry seeds.",
    "Winter solstice sun rays paint a cardinal's plumage with copper hues.",
    "Urban heat islands cool near water features attracting vigilant cardinals.",
    "High school courtyard habitat project records its resident cardinal guarding turf.",
    "Wave of cicada song accompanies a cardinal feasting on emerging insects.",
    "Community orchard ladders lean as cardinals scout for ripe cherries.",
    "Riparian buffer plantings succeed—cardinals now nest in dense dogwoods.",
    "Back porch thermometers track a cold snap while a cardinal puffs its feathers.",
    "Trail cameras capture a cardinal hopping between milkweed stalks.",
    "Urban balcony planters lure a curious cardinal to fresh water bowls.",
    "Schoolyard prairie patch gives students daily views of territorial countersinging.",
    "Citizen science route 42 notes a cardinal pair exchanging beak-to-beak feeding.",
    "Reclaimed strip mine grasses now hold an expanding cardinal population.",
    "Quiet cul-de-sac hedges hide fledglings practicing short flights.",
    "River overlook signage interprets cardinal courtship as visitors observe live displays.",
    "Library rain garden hosts a cardinal defending winter food resources.",
    "Neighborhood Christmas bird count tallies an unusually early singing male.",
    "Wetland mitigation site flourishes with dogwoods supporting bright red residents.",
    "Community compost pile teems with beetles collected for hungry chicks.",
    "Historic battlefield meadows now double as cardinal breeding grounds.",
    "Campus arboretum fountains add humidity for cardinals preening between classes.",
]

BEHAVIOR_INSIGHTS = [
    "Males flash scarlet coats to signal territory quality, a cue backed by reproductive success studies.",
    "Females select nest sites near dense cover, reflecting decades of predator avoidance research.",
    "Their duets synchronize pair bonds, mirroring findings from acoustic monitoring projects.",
    "Beak-to-beak courtship feeding transfers carotenoids that enhance plumage brilliance in later molts.",
    "Juveniles shadow parents for nearly a month, consistent with banding recapture timelines.",
    "Subsong practice hones young males' dialects, matching spectrogram analyses of regional accents.",
    "Seasonal diet shifts toward insects provide vital protein for developing chicks, confirmed by crop studies.",
    "Cardinals defend winter caches vigorously, aligning with bioenergetics models for non-migratory birds.",
    "Molting periods temporarily mute plumage saturation, a tradeoff documented in long-term photo datasets.",
    "Researchers note that urban noise forces cardinals to sing at higher pitches to cut through traffic hum.",
    "Citizen science data links snowfall to higher feeder visitation rates as natural forage gets buried.",
    "Long-term telemetry shows pairs remaining within a few acres year-round, demonstrating strong site fidelity.",
    "Stable isotope analysis reveals cardinals incorporate suburban ornamental berries each winter.",
    "Nest success climbs when native shrubs dominate, supporting restoration planting guidelines.",
    "Climate trend reports suggest northward range expansion over the past three decades.",
    "Microhabitat studies confirm cardinals favor horizontal branches for nest placement.",
    "Predator monitoring shows alarm calls increase near Cooper's hawk flyovers.",
    "Feather microstructure research explains how their reds stay vivid despite sun exposure.",
    "Tracking projects show males escorting fledglings while females initiate second broods.",
    "Night roost counts reveal family groups sharing sheltered thickets for warmth.",
]

SUPPORTING_DETAILS = [
    "Local extension programs recommend layered shrubs to mimic this protective cover.",
    "Audubon community science initiatives provide the call records backing the observation.",
    "Regional climate dashboards document the microclimate shifts shaping this behavior.",
    "Naturalists log similar scenes in eBird checklists during peak breeding season.",
    "State wildlife agencies cite this adaptation in management plans for suburban greenspaces.",
    "Urban ecology studies highlight the role of native fruiting plants sustaining cardinals.",
    "Master naturalist volunteers verify the pattern during weekly monitoring routes.",
    "Migratory bird treaties emphasize backyard stewardship that supports resident species like cardinals.",
    "Habitat restoration reports showcase cardinals as flagship indicators of project success.",
    "Environmental educators weave this research into schoolyard biodiversity lessons.",
]

HASHTAG_SETS = [
    "#NorthernCardinal #BirdBehavior #Ornithology #BackyardBirding #NatureJournal",
    "#CardinalFacts #CitizenScience #BirdWatching #Conservation #WildlifeWednesday",
    "#BirdsOfNorthAmerica #FieldNotes #UrbanEcology #HabitatRestoration #NaturePhotography",
    "#Songbirds #EcoResearch #NativePlants #GardenForWildlife #BirdNerd",
    "#FeederWatch #AvianScience #ClimateTrends #BirdingCommunity #NatureLovers",
    "#BrightFeathers #BirdingDaily #EcosystemHealth #OutdoorEducation #ScienceCommunication",
    "#LocalBirds #Audubon #BackyardHabitat #BirdStudy #STEMeducation",
    "#Redbird #WildlifeScience #EnvironmentalStewardship #BioDiversity #LearnBirding",
    "#BirdBanding #NestWatch #BehavioralEcology #NatureFieldLab #ExploreNature",
    "#CardinalStories #ResearchBased #EcoData #LoveBirds #InspireConservation",
]

COLOR_PALETTES = [
    ((233, 60, 72), (155, 18, 32), (14, 14, 22), (245, 220, 200)),
    ((219, 45, 65), (140, 20, 27), (20, 20, 28), (250, 230, 210)),
    ((226, 58, 79), (150, 30, 40), (15, 15, 25), (242, 218, 194)),
    ((230, 62, 80), (158, 40, 52), (18, 16, 28), (244, 226, 204)),
]

IMAGE_SIZE = (768, 768)


def lerp_color(c1: Tuple[int, int, int], c2: Tuple[int, int, int], t: float) -> Tuple[int, int, int]:
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


def draw_gradient_background(draw: ImageDraw.ImageDraw, size: Tuple[int, int], base_color: Tuple[int, int, int], sky_color: Tuple[int, int, int]):
    width, height = size
    for y in range(height):
        ratio = y / (height - 1)
        color = lerp_color(sky_color, base_color, ratio)
        draw.line([(0, y), (width, y)], fill=color, width=1)


def draw_branch(draw: ImageDraw.ImageDraw, rng: random.Random, size: Tuple[int, int], accent_color: Tuple[int, int, int]):
    width, height = size
    start_x = -width * 0.2
    start_y = height * (0.6 + rng.random() * 0.15)
    end_x = width * (1.1 + rng.random() * 0.1)
    end_y = start_y - height * (0.05 + rng.random() * 0.05)
    thickness = int(14 + rng.random() * 6)
    draw.line([(start_x, start_y), (end_x, end_y)], fill=accent_color, width=thickness)
    for _ in range(3):
        branch_start = rng.uniform(0.3, 0.9)
        bend = rng.uniform(-0.15, 0.15)
        bx1 = start_x + (end_x - start_x) * branch_start
        by1 = start_y + (end_y - start_y) * branch_start
        bx2 = bx1 + width * 0.2 * (0.5 - branch_start) * bend
        by2 = by1 - height * 0.12 * rng.random()
        draw.line([(bx1, by1), (bx2, by2)], fill=accent_color, width=max(6, thickness - 6))


def draw_cardinal(draw: ImageDraw.ImageDraw, rng: random.Random, size: Tuple[int, int], body_color: Tuple[int, int, int], shadow_color: Tuple[int, int, int]):
    width, height = size
    center_x = width * (0.45 + rng.uniform(-0.05, 0.05))
    center_y = height * (0.45 + rng.uniform(-0.03, 0.05))
    body_width = width * (0.32 + rng.uniform(-0.02, 0.04))
    body_height = height * (0.37 + rng.uniform(-0.02, 0.04))

    # Tail
    tail_length = body_height * 0.9
    tail_width = body_width * 0.35
    tail_points = [
        (center_x + body_width * 0.2, center_y + body_height * 0.1),
        (center_x + body_width * 0.2 + tail_width, center_y + body_height * 0.1 + tail_length * 0.15),
        (center_x + body_width * 0.08, center_y + body_height * 0.1 + tail_length),
        (center_x - tail_width * 0.35, center_y + body_height * 0.1 + tail_length * 0.85),
    ]
    draw.polygon(tail_points, fill=body_color)

    # Body ellipse
    body_bbox = [
        center_x - body_width,
        center_y - body_height * 0.6,
        center_x + body_width,
        center_y + body_height * 0.8,
    ]
    draw.ellipse(body_bbox, fill=body_color)

    # Wing (shadow tone)
    wing_bbox = [
        center_x - body_width * 0.7,
        center_y - body_height * 0.1,
        center_x + body_width * 0.6,
        center_y + body_height * 0.9,
    ]
    draw.ellipse(wing_bbox, fill=shadow_color)

    # Head
    head_radius = body_width * 0.55
    head_center = (center_x - body_width * 0.45, center_y - body_height * 0.35)
    head_bbox = [
        head_center[0] - head_radius,
        head_center[1] - head_radius,
        head_center[0] + head_radius,
        head_center[1] + head_radius,
    ]
    draw.ellipse(head_bbox, fill=body_color)

    # Mask
    mask_radius = head_radius * 0.9
    mask_bbox = [
        head_center[0] - mask_radius,
        head_center[1] - mask_radius * 0.75,
        head_center[0] + mask_radius * 0.8,
        head_center[1] + mask_radius * 0.8,
    ]
    draw.ellipse(mask_bbox, fill=(30, 30, 35))

    # Crest
    crest_height = head_radius * 1.2
    crest_points = [
        (head_center[0] - head_radius * 0.4, head_center[1] - head_radius * 1.2),
        (head_center[0] + head_radius * 0.2, head_center[1] - head_radius * 1.4),
        (head_center[0] + head_radius * 0.5, head_center[1] - head_radius * 0.6),
    ]
    draw.polygon(crest_points, fill=body_color)

    # Beak
    beak_length = head_radius * 0.9
    beak_height = head_radius * 0.5
    beak_points = [
        (head_center[0] + head_radius * 0.6, head_center[1] - beak_height * 0.2),
        (head_center[0] + head_radius * 1.6, head_center[1] + beak_height * 0.2),
        (head_center[0] + head_radius * 0.6, head_center[1] + beak_height * 0.6),
    ]
    draw.polygon(beak_points, fill=(235, 140, 40))

    # Eye
    eye_radius = head_radius * 0.18
    eye_center = (head_center[0] + head_radius * 0.2, head_center[1] - head_radius * 0.35)
    eye_bbox = [
        eye_center[0] - eye_radius,
        eye_center[1] - eye_radius,
        eye_center[0] + eye_radius,
        eye_center[1] + eye_radius,
    ]
    draw.ellipse(eye_bbox, fill=(240, 240, 240))
    pupil_radius = eye_radius * 0.55
    pupil_bbox = [
        eye_center[0] - pupil_radius,
        eye_center[1] - pupil_radius,
        eye_center[0] + pupil_radius,
        eye_center[1] + pupil_radius,
    ]
    draw.ellipse(pupil_bbox, fill=(20, 20, 25))

    # Legs
    leg_color = (75, 45, 40)
    for offset in (-0.1, 0.1):
        foot_x = center_x + body_width * offset
        foot_y = center_y + body_height * 0.75
        draw.line(
            [
                (foot_x, center_y + body_height * 0.25),
                (foot_x + width * 0.05 * offset, foot_y),
            ],
            fill=leg_color,
            width=8,
        )
        claw_spread = width * 0.04
        draw.line(
            [
                (foot_x, foot_y),
                (foot_x + claw_spread, foot_y + height * 0.02),
            ],
            fill=leg_color,
            width=6,
        )
        draw.line(
            [
                (foot_x, foot_y),
                (foot_x - claw_spread, foot_y + height * 0.02),
            ],
            fill=leg_color,
            width=6,
        )


caption_records = []

combo_pool = list(product(range(len(SCENE_DESCRIPTIONS)), range(len(BEHAVIOR_INSIGHTS)), range(len(SUPPORTING_DETAILS))))
random.shuffle(combo_pool)
selected_indices = combo_pool[:50]

for idx, combo in enumerate(selected_indices, start=1):
    scene_idx, behavior_idx, support_idx = combo
    rng = random.Random(10_000 + idx * 97)
    palette = COLOR_PALETTES[idx % len(COLOR_PALETTES)]
    body_color, shadow_color, branch_color, sky_color = palette

    image = Image.new('RGB', IMAGE_SIZE)
    draw = ImageDraw.Draw(image)
    draw_gradient_background(draw, IMAGE_SIZE, base_color=palette[3], sky_color=(8, 24, 42))
    draw_branch(draw, rng, IMAGE_SIZE, accent_color=branch_color)
    draw_cardinal(draw, rng, IMAGE_SIZE, body_color=body_color, shadow_color=shadow_color)

    image_path = IMAGE_DIR / f"cardinal_{idx:02d}.png"
    image.save(image_path, format='PNG')

    scene = SCENE_DESCRIPTIONS[scene_idx]
    behavior = BEHAVIOR_INSIGHTS[behavior_idx]
    support = SUPPORTING_DETAILS[support_idx]
    hashtags = HASHTAG_SETS[idx % len(HASHTAG_SETS)]
    caption_text = f"{scene} {behavior} {support} {hashtags}"

    caption_records.append((image_path.name, caption_text))

with CAPTIONS_PATH.open('w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['filename', 'caption'])
    for record in caption_records:
        writer.writerow(record)

zip_path = Path('cardinal_package.zip')
if zip_path.exists():
    zip_path.unlink()

import zipfile

with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
    for image_file, _ in caption_records:
        archive.write(IMAGE_DIR / image_file, arcname=f'images/{image_file}')
    archive.write(CAPTIONS_PATH, arcname='captions.csv')

print(f'Generated {len(caption_records)} images and captions. Zip archive: {zip_path}')
