const elements = {
    status: document.getElementById('status'),
    display: document.getElementById('gamepad-display'),
    info: document.getElementById('gamepad-info'),
    name: document.getElementById('gamepad-name'),
    knob: document.getElementById('stick-knob'),
    axisValue: document.getElementById('axis-value'),
    btnA: document.getElementById('btn-a'),
    btnB: document.getElementById('btn-b'),
    vibrateToggle: document.getElementById('vibrate-toggle'),
};

let activeGamepad = null;

function onConnect(e) {
    activeGamepad = e.gamepad.index;

    elements.status.textContent = 'Connected';
    elements.status.classList.add('connected');
    elements.display.classList.remove('hidden');
    elements.info.classList.remove('hidden');
    elements.name.textContent = e.gamepad.id;
}

function onDisconnect(e) {
    if (e.gamepad.index === activeGamepad) {
        activeGamepad = null;

        elements.status.textContent = 'Waiting for controller';
        elements.status.classList.remove('connected');
        elements.display.classList.add('hidden');
        elements.info.classList.add('hidden');
    }
}

function updateDisplay(gamepad) {
    const x = gamepad.axes[0] || 0;

    const padding = 40;
    const trackWidth = elements.knob.parentElement.offsetWidth;
    const usableWidth = trackWidth - padding * 2;
    const position = padding + ((x + 1) / 2) * usableWidth;
    const percentage = (position / trackWidth) * 100;

    elements.knob.style.left = `${percentage}%`;
    elements.axisValue.textContent = x.toFixed(2);

    const aPressed = gamepad.buttons[0]?.pressed || false;
    const bPressed = gamepad.buttons[1]?.pressed || false;

    elements.btnA.classList.toggle('pressed', aPressed);
    elements.btnB.classList.toggle('pressed', bPressed);
}

function loop() {
    if (activeGamepad !== null) {
        const gamepad = navigator.getGamepads()[activeGamepad];
        if (gamepad) {
            updateDisplay(gamepad);
        }
    }
    requestAnimationFrame(loop);
}

window.addEventListener('gamepadconnected', onConnect);
window.addEventListener('gamepaddisconnected', onDisconnect);

let vibrationInterval = null;

function startVibration() {
    if (activeGamepad === null) return;

    const gamepad = navigator.getGamepads()[activeGamepad];
    if (!gamepad?.vibrationActuator) return;

    gamepad.vibrationActuator.playEffect('dual-rumble', {
        startDelay: 0,
        duration: 1000,
        weakMagnitude: 1.0,
        strongMagnitude: 1.0,
    });

    vibrationInterval = setInterval(() => {
        const gp = navigator.getGamepads()[activeGamepad];
        if (gp?.vibrationActuator) {
            gp.vibrationActuator.playEffect('dual-rumble', {
                startDelay: 0,
                duration: 1000,
                weakMagnitude: 1.0,
                strongMagnitude: 1.0,
            });
        }
    }, 900);
}

function stopVibration() {
    if (vibrationInterval) {
        clearInterval(vibrationInterval);
        vibrationInterval = null;
    }

    if (activeGamepad !== null) {
        const gamepad = navigator.getGamepads()[activeGamepad];
        if (gamepad?.vibrationActuator) {
            gamepad.vibrationActuator.reset();
        }
    }
}

elements.vibrateToggle.addEventListener('change', (e) => {
    if (e.target.checked) {
        startVibration();
    } else {
        stopVibration();
    }
});

loop();
