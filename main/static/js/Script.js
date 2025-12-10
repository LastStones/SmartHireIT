// statistic settings
let statistic = document.querySelector('.statistic__body');
let numbers = document.querySelectorAll('.statistic__value');
let arr = [];
let stop = null;
let max = 0;

if (numbers) {
	numbers.forEach((item) => {
		arr.push(+item.textContent);
		item.textContent = 0;
	});

	arr.forEach(function (item) {
		if (item > max)
			max = item;
	});
}

if (statistic && numbers) {
	window.addEventListener('scroll', setNumbers);
	window.addEventListener('load', setNumbers);
}

function setNumbers() {
	if (statistic.getBoundingClientRect().top <= window.innerHeight) {
		if (stop == null) {
			stop = setInterval(function () {
				for (let i = 0; i < arr.length; i++) {
					let cof = Math.ceil(arr[i] / 100);
					if (numbers[i].textContent < arr[i]) {
						numbers[i].textContent = +numbers[i].textContent + cof;
					} else if (numbers[i].textContent > arr[i]) {
						numbers[i].textContent = arr[i];
					} else if (numbers[i].textContent >= max) {
						clearInterval(stop);
					}
				}
			}, 50);
		}
	}
}
document.addEventListener("DOMContentLoaded", () => {
    // Появление элементов при скролле
    const items = document.querySelectorAll('.fade-up');
    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry=>{
            if(entry.isIntersecting){
                entry.target.classList.add("show");
            }
        });
    }, { threshold: 0.3 });
    items.forEach(el => observer.observe(el));

    // Предупреждение при закрытии страницы
    let formSubmitted = false;
    const form = document.querySelector('form');
    const deleteButton = form.querySelector('button[type="submit"]');

    form.addEventListener('submit', () => {
        formSubmitted = true;
    });

    window.addEventListener('beforeunload', function(e) {
        if (!formSubmitted) {
            const message = 'Вы уверены, что хотите покинуть страницу? Изменения не будут сохранены.';
            e.returnValue = message;
            return message;
        }
    });

    // Подтверждение удаления
    deleteButton.addEventListener('click', function(e) {
        const confirmed = confirm('Вы точно хотите удалить вакансию? Это действие нельзя отменить.');
        if (!confirmed) e.preventDefault();
    });
});
