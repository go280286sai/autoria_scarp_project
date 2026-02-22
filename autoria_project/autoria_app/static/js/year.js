const set_year = async () => {
    const input = document.getElementById('myInput');
    const button = document.getElementById('myButton');
    button.addEventListener('click', async () => {
        const year = input.value;
        try {
            let target = document.getElementById("group_year")
            let response = await fetch(`/api/v1/year/?year=${year}`);
            if (response.ok) {
                let groups = await response.json();
                let data = groups.data['groups']
                let image = groups.data['image']
                let count = data['count'].length
                let text = `<table class = "table table-dark" >
            <thead>
                <th>#</th>
                <th>Name</th>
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
                             
                             <td>${data['name'][i]}</td>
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


set_year()