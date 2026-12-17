(() => {
    const url = new URL(window.location.href);
    const isReviewSite = url.hostname === 'llinois-behavioral-health-group.vercel.app';
    if (!isReviewSite && url.searchParams.get('hero-review') !== '1') return;

    const gallery = document.querySelector('#hero-review');
    const hero = document.querySelector('.intro .hero-photo img');
    const controls = gallery.querySelector('.hero-review-options');
    const selection = gallery.querySelector('.hero-review-selection');
    const status = gallery.querySelector('.hero-review-status');
    const assetDirectory = '/assets/ibhg/hero-review/';
    const photos = [
        { file: '26448064', label: 'Family hug', alt: 'Parents and two children sharing a joyful hug in a sunny park', crop: '35%' },
        { file: '8236414', label: 'On the grass', alt: 'Two parents and their young child lying together on a park lawn', crop: '73%' },
        { file: '6182104', label: 'Shoulder ride', alt: 'A laughing child riding on a parent’s shoulders in a park', crop: '27%' },
        { file: '8055684', label: 'Neighborhood walk', alt: 'A family walking and chatting on a leafy neighborhood sidewalk', crop: '31%' },
        { file: 'N-play', label: 'Playing in the sun', alt: 'An adult and three children playing on a grassy lawn in the sunshine', crop: '25%' },
        { file: '8914026', label: 'Family race', alt: 'A family with two children running together up a grassy hill', crop: '49%' },
        { file: '6509333', label: 'Park portrait', alt: 'Two parents and their young daughter smiling together outdoors', crop: '22%' },
        { file: 'U-father', label: 'Father and son', alt: 'A father and his young son smiling together in a park', crop: '8%' }
    ];

    let current = 0;
    let latestRequest = 0;
    const buttons = photos.map((photo, index) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'hero-review-option';
        button.setAttribute('aria-pressed', String(index === current));

        const thumbnail = new Image();
        thumbnail.alt = '';
        thumbnail.width = 240;
        thumbnail.height = 144;
        thumbnail.fetchPriority = 'low';
        thumbnail.decoding = 'async';
        thumbnail.style.objectPosition = `50% ${photo.crop}`;
        thumbnail.src = `${assetDirectory}${photo.file}.webp`;

        const caption = document.createElement('span');
        caption.textContent = `${index + 1}. ${photo.label}`;
        button.append(thumbnail, caption);
        button.addEventListener('click', () => choosePhoto(index));
        controls.append(button);
        return { button, thumbnail };
    });

    async function choosePhoto(index) {
        const request = ++latestRequest;
        status.textContent = '';
        if (index === current) return;

        const { thumbnail } = buttons[index];
        if (!thumbnail.complete) status.textContent = `Loading photo ${index + 1}…`;
        try {
            await thumbnail.decode();
        } catch {
            if (request === latestRequest) status.textContent = 'This photo could not load. Try another photo.';
            return;
        }
        if (request !== latestRequest) return;

        const photo = photos[index];
        hero.style.setProperty('--home-hero-photo-y', photo.crop);
        hero.alt = photo.alt;
        hero.src = thumbnail.src;
        buttons[current].button.setAttribute('aria-pressed', 'false');
        buttons[index].button.setAttribute('aria-pressed', 'true');
        current = index;
        selection.textContent = `Photo ${index + 1} of ${photos.length} · ${photo.label}`;
        status.textContent = '';
    }

    controls.addEventListener('keydown', event => {
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
        event.preventDefault();
        const focused = buttons.findIndex(({ button }) => button === document.activeElement);
        const step = event.key === 'ArrowRight' ? 1 : -1;
        const next = ((focused === -1 ? current : focused) + step + photos.length) % photos.length;
        buttons[next].button.focus();
        choosePhoto(next);
    });

    gallery.hidden = false;
})();
