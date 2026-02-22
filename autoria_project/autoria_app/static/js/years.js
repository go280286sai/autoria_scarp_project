
const get_years = async () => {
    try {
        let target = document.getElementById("group_years")
        let response = await fetch("/api/v1/years/");
        if (response.ok) {
            let groups = await response.json();
            let data = groups.data['groups']
            let image = groups.data['image']
            let count = data['count'].length
                let text = `<table class = "table table-dark" >
            <thead>
                <th>#</th>
                <th>Year</th>
                <th>Name</th>
                <th>Mean</th>
                <th>Max</th>
                <th>Min</th>
                <th>Count</th>
            </thead>
            <tbody>
            </tbody>`
                    for(let i=0; i<count; i++){
                        text += `
                        <tr>
                             <td>${i+1}</td>
                             <td>${data['year'][i]}</td>
                             <td>${data['name'][i]}</td>
                             <td>${data['mean'][i]}</td>
                             <td>${data['max'][i]}</td>
                             <td>${data['min'][i]}</td>
                             <td>${data['count'][i]}</td>
                             
                        </tr>`
                    }
            text +=`</table>`
            text += ` <img src="/static/files/${image}" alt="">`
            target.innerHTML = text
        } else {
            console.error("Ошибка запроса:", response.status);
        }
    } catch (err) {
        console.error("Ошибка:", err);
    }
};


get_years()