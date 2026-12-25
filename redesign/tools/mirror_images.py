"""Images for the MirrorOS case (own project, so the files may live in the repo).

    python3 redesign/tools/mirror_images.py <story_archive folder of the mirror project>

The source is the project's own story archive (photos from the build, and screens captured from saved
versions and the current code at the mirror's real viewport). Writes WebP into a-v3/assets/img and the
entries into parts/img-manifest.json. If an image changes, change its name too (one-year cache).
Left out on purpose: terminal proofs (they show local and VPN addresses) and the first MirrorOS screen (city).
"""
import json, pathlib, sys
from PIL import Image

TOOLS = pathlib.Path(__file__).resolve().parent
IMG = TOOLS.parent / 'a-v3' / 'assets' / 'img'
MAN = TOOLS / 'parts' / 'img-manifest.json'

TALL = [360, 640]     # 1080 x 1920 mirror screens
PHONE = [300, 560]    # 1170 x 2532 remote screens
WIDE = [800, 1440]    # compare pages, 2880 x 2000
PHOTO = [640, 1024]   # build photos

JOBS = [
    # cover and prologue
    ('05_ui_evolution/early_iteration_09.jpg', 'mir-room', [480, 585]),
    ('10_spellcast_evolution/07_now_dual_ring.jpg', 'mir-dual-ring', TALL),
    ('12_mirror_today/01_clock_editorial.jpg', 'mir-clock-editorial', TALL),
    # 01 getting in
    ('01_teardown_and_stock/teardown_01.jpg', 'mir-recovery', [400, 512]),
    ('01_teardown_and_stock/teardown_03.jpg', 'mir-board', [600, 786]),
    ('01_teardown_and_stock/teardown_05.jpg', 'mir-soc', PHOTO),
    ('01_teardown_and_stock/teardown_08.jpg', 'mir-header', [600, 885]),
    # 02 first iterations
    ('03_boot_logo_and_35mm_halation/02_35mm_halation_keyframes.png', 'mir-halation', [600, 814]),
    ('05_ui_evolution/early_iteration_06.jpg', 'mir-first-spell', [360, 489]),
    ('05_ui_evolution/early_iteration_08.png', 'mir-first-remote', [360, 450]),
    ('12_mirror_today/00_clock_dec01_for_comparison.jpg', 'mir-clock-dec01', TALL),
    ('10_spellcast_evolution/01_dec02_approved_ring_focus_glyphs.jpg', 'mir-ring-focus', TALL),
    # 03 features
    ('06_calibration_and_gles3_ambient/01_dng_calibration_chart.png', 'mir-calibration', TALL),
    ('06_calibration_and_gles3_ambient/02_gles3_25d_rain_60fps.png', 'mir-rain', TALL),
    ('06_calibration_and_gles3_ambient/04_gles3_ember.png', 'mir-ember', TALL),
    ('10_spellcast_evolution/03_dec02_35mm_v1_ring_light.jpg', 'mir-35mm-ring', TALL),
    ('10_spellcast_evolution/08_now_single_ring.jpg', 'mir-single-ring', TALL),
    ('11_organic_motion/03_now_organic_webgl.jpg', 'mir-organic', TALL),
    ('10_spellcast_evolution/10_ring_switch_scatter_frames.jpg', 'mir-scatter', [600, 800]),
    ('08_vision_and_hardware/01_vision_lab_standby.jpg', 'mir-vision-lab', TALL),
    ('13_voice/01_remote_voice_commands_sheet.jpg', 'mir-voice', PHONE),
    ('14_ring_light/01_old_face.jpg', 'mir-ring-before', TALL),
    ('14_ring_light/02_ring_d.jpg', 'mir-ring-light', TALL),
    ('14_ring_light/05_influence.jpg', 'mir-influence', TALL),
    # 04 weather and sky
    ('16_ambient_sky/01_live_sunrise_real_sky.jpg', 'mir-live-sunrise', TALL),
    ('16_ambient_sky/02_dawn.jpg', 'mir-dawn-sky', TALL),
    ('16_ambient_sky/03_rain_city_across_street.jpg', 'mir-rain-city', TALL),
    ('16_ambient_sky/05_mist.jpg', 'mir-mist', TALL),
    ('16_ambient_sky/06_remote_tonight_card.jpg', 'mir-tonight', PHONE),
    ('16_ambient_sky/07_remote_simulate_card.jpg', 'mir-simulate', PHONE),
    ('15_astro_moon/03_nasa_colour_and_height.jpg', 'mir-moon-maps', [512]),
    ('15_astro_moon/02_moon_every_scene_and_phase.jpg', 'mir-moon-scenes', [600, 1200]),
    # 05 interface
    ('17_proposals/01_ambient_info_directions.jpg', 'mir-proposal-sky', [390, 780]),
    ('17_proposals/02_remote_proposals.jpg', 'mir-proposal-remote', [470, 947]),
    ('09_halation_glyph_remote/01_remote_dec01_bare_glass.jpg', 'mir-remote-dec01', PHONE),
    ('09_halation_glyph_remote/02_remote_dec02_ring_focus.jpg', 'mir-remote-dec02', PHONE),
    ('09_halation_glyph_remote/03_remote_now_clock.jpg', 'mir-remote-clock', PHONE),
    ('09_halation_glyph_remote/11_light_draft_P1_big_sliders.jpg', 'mir-draft-p1', [300, 390]),
    ('09_halation_glyph_remote/12_light_draft_P6_circles.jpg', 'mir-draft-p6', [300, 348]),
    ('09_halation_glyph_remote/13_light_draft_P10_pull_into_follow.jpg', 'mir-draft-p10', [300, 348]),
    ('09_halation_glyph_remote/14_light_draft_S1_seal_strip.jpg', 'mir-draft-s1', [300, 390]),
    ('09_halation_glyph_remote/07_dec09_studio_light_circles.jpg', 'mir-light-circles', PHONE),
    ('09_halation_glyph_remote/09_dec09_screen_off_clock.jpg', 'mir-screen-off', PHONE),
    ('09_halation_glyph_remote/15_logo_transition_options_ABC.jpg', 'mir-logo-transition', [600, 800]),
    # 06 testing
    ('10_spellcast_evolution/05_compare_35mm_v1_savepoint_vs_now.jpg', 'mir-compare-35mm', WIDE),
    ('10_spellcast_evolution/06_compare_edge_parting_before_after.jpg', 'mir-compare-edge', WIDE),
    # 07 today
    ('12_mirror_today/02_clock_monolith.jpg', 'mir-clock-monolith', TALL),
    ('12_mirror_today/03_clock_didone.jpg', 'mir-clock-didone', TALL),
    ('12_mirror_today/04_clock_nerv.jpg', 'mir-clock-nerv', TALL),
]


def save(im, name, widths):
    widths = [w for w in widths if w <= im.width] or [im.width]
    for w in widths:
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(IMG / f'{name}-{w}.webp', quality=86, method=6)
    return {'name': name, 'w': widths[-1], 'h': round(im.height * widths[-1] / im.width), 'sizes': widths}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1])
    man = json.loads(MAN.read_text())
    from PIL import ImageFilter
    for f, n, ws in JOBS:
        im = Image.open(src / f).convert('RGB')
        if n == 'mir-room':   # the mirror shows its local IP address on screen: blur it
            box = (285, 800, 410, 845)
            im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(9)), box)
        e = save(im, n, ws)
        man[f'local:{n}'] = e
        print('wrote', e)
    # Home card (same 1005 x 566 frame as the other product card): four mirror screens standing on black glass.
    from PIL import ImageDraw
    card = Image.new('RGB', (2010, 1132), (10, 9, 14))
    shots = ['10_spellcast_evolution/07_now_dual_ring.jpg', '16_ambient_sky/01_live_sunrise_real_sky.jpg',
             '14_ring_light/02_ring_d.jpg', '16_ambient_sky/03_rain_city_across_street.jpg']
    h = 780; w = round(h * 1082 / 1922); gap = 48; x0 = (2010 - 4 * w - 3 * gap) // 2
    for i, f in enumerate(shots):
        im = Image.open(src / f).convert('RGB').resize((w, h), Image.LANCZOS)
        mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255)
        card.paste(im, (x0 + i * (w + gap), (1132 - h) // 2), mask)
    e = save(card, 'mir-card-sky', [640, 1005, 1600, 2010]); man['local:mir-card-sky'] = e; print('wrote', e)
    MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
