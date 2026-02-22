const get_types = async () => {
    try {
        let target = document.getElementById("group_types")
        let response = await fetch("/api/v1/types/");
        if (response.ok) {
            let groups = await response.json();
            let data = groups.data['groups']
            let image = groups.data['image']
            let count = data['count'].length
                let text = `<table class = "table table-dark" >
            <thead>
                <th>#</th>
                <th>Type</th>
                <th>Count</th>
                <th>Percent</th>
            </thead>
            <tbody>
            </tbody>`
                    for(let i=0; i<count; i++){
                        text += `
                        <tr>
                             <td>${i+1}</td>
                             <td>${data['type'][i]}</td>
                             <td>${data['count'][i]}</td>
                             <td>${data['percent'][i]}</td>
                             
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


get_types()