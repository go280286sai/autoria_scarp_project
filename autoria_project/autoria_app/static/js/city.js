const set_city = async () => {
    const city = document.getElementById('myInputCity');
    const model = document.getElementById('myInputNameCity');
    const button = document.getElementById('myButtonCity');
    button.addEventListener('click', async () => {
        const city_val = city.value;
        const model_val = model.value;
        try {
            let target = document.getElementById("group_city")
            let response = await fetch(`/api/v1/city/?city=${city_val}&name=${model_val}`);
            if (response.ok) {
                let groups = await response.json();
                let data = groups.data['groups']
                let image = groups.data['image']
                let count = data['count'].length
                let text = `<table class = "table table-dark" >
            <thead>
                <th>#</th>
                <th>Title</th>
                <th>Mean</th>
                <th>Max</th>
                <th>Min</th>
                <th>Count</th>
                <th>Percent</th>
            </thead>
            <tbody>
            </tbody>`
                for (let i = 0; i < count; i++) {
                    text += `
                        <tr>
                             <td>${i}</td>
                             
                             <td>${data['title'][i]}</td>
                             <td>${data['mean'][i]}</td>
                             <td>${data['max'][i]}</td>
                             <td>${data['min'][i]}</td>
                             <td>${data['count'][i]}</td>
                             <td>${data['percent'][i]}</td>

                        </tr>`
                }
                text += `</table>`
                text += ` <img src="/static/files/${image}" alt="">`
                target.innerHTML = text
            } else {
                console.error("Ошибка запроса:", response.status);
            }
        } catch (err) {
            console.error("Ошибка:", err);
        }
    });
};


set_city()