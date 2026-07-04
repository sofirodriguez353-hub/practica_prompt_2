document.addEventListener('DOMContentLoaded', function () {
    const deleteForms = document.querySelectorAll('form[action*="eliminar"]');
    deleteForms.forEach(form => {
        form.addEventListener('submit', function (event) {
            if (!confirm('¿Realmente quieres eliminar este registro?')) {
                event.preventDefault();
            }
        });
    });

    const themeToggle = document.getElementById('theme-toggle');
    const html = document.documentElement;
    const storedTheme = localStorage.getItem('familybank-theme') || 'light';

    const updateTheme = (theme) => {
        html.dataset.theme = theme;
        localStorage.setItem('familybank-theme', theme);
        const icon = theme === 'dark' ? '☀️' : '🌙';
        const label = theme === 'dark' ? 'Modo claro' : 'Modo oscuro';
        themeToggle.querySelector('.theme-icon').textContent = icon;
        themeToggle.querySelector('.theme-label').textContent = label;
    };

    if (themeToggle) {
        updateTheme(storedTheme);
        themeToggle.addEventListener('click', function () {
            const nextTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
            updateTheme(nextTheme);
        });
    }
});
