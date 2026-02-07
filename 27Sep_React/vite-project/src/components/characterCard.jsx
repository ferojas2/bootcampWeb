


export default function charactercard({nombre,edad,imagen})
{
    return
           <section className="card">
            <img src={imagen} alt={nombre} className="card-img" />
            <div className="card-body">
                <h2>{nombre}</h2>
                <p> edad: {edad} </p>
            </div>
            </section>
}