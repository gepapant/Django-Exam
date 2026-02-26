document.addEventListener('DOMContentLoaded', () => {
const input = document.getElementById('liveSearch');
const movies = document.querySelectorAll('.movie-item');


if (!input) return;


input.addEventListener('keyup', () => {
const value = input.value.toLowerCase();


movies.forEach(movie => {
const title = movie.textContent.toLowerCase();
movie.style.display = title.includes(value) ? 'block' : 'none';
});
});
});