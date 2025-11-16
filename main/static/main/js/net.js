const canvas = document.getElementById('intro-net');
const ctx = canvas.getContext('2d');
let width, height, particles = [];

function resizeCanvas() {
    width = canvas.width = canvas.offsetWidth;
    height = canvas.height = canvas.offsetHeight;
    initParticles();
}
window.addEventListener('resize', resizeCanvas);
resizeCanvas();

let mouse = { x: null, y: null };
window.addEventListener('mousemove', e => {
    const rect = canvas.getBoundingClientRect();
    mouse.x = e.clientX - rect.left;
    mouse.y = e.clientY - rect.top;
});

function initParticles() {
    particles = [];
    for (let i = 0; i < 80; i++) {
        particles.push({
            x: Math.random() * width,
            y: Math.random() * height,
            vx: (Math.random() - 0.5) * 0.6,
            vy: (Math.random() - 0.5) * 0.6,
            radius: 1 + Math.random() * 1.5
        });
    }
}

function draw() {
    ctx.clearRect(0, 0, width, height);

    for (let p of particles) {
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
        ctx.fillStyle = "#ff5c33";
        ctx.fill();

        p.x += p.vx;
        p.y += p.vy;

        if (p.x < 0 || p.x > width) p.vx *= -1;
        if (p.y < 0 || p.y > height) p.vy *= -1;

        for (let q of particles) {
            let dx = p.x - q.x;
            let dy = p.y - q.y;
            let dist = Math.sqrt(dx * dx + dy * dy);
            if (dist < 120) {
                ctx.beginPath();
                ctx.strokeStyle = `rgba(255,92,51,${1 - dist / 120})`;
                ctx.lineWidth = 0.4;
                ctx.moveTo(p.x, p.y);
                ctx.lineTo(q.x, q.y);
                ctx.stroke();
            }
        }

        if (mouse.x && mouse.y) {
            let dxm = p.x - mouse.x;
            let dym = p.y - mouse.y;
            let mdist = Math.sqrt(dxm * dxm + dym * dym);
            if (mdist < 150) {
                ctx.beginPath();
                ctx.strokeStyle = `rgba(255,92,51,${1 - mdist / 150})`;
                ctx.lineWidth = 0.8;
                ctx.moveTo(p.x, p.y);
                ctx.lineTo(mouse.x, mouse.y);
                ctx.stroke();
            }
        }
    }

    requestAnimationFrame(draw);
}

draw();
