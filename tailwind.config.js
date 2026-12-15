/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        "./portal/templates/**/*.html",
        "./portal/static/portal/js/**/*.js"
    ],
    theme: {
        extend: {
            colors: {
                sxnavy: "#203a70",
                sxmaroon: "#b33d59",
                sxblue: "#2d86ea"
            }
        }
    },
    plugins: []
};
