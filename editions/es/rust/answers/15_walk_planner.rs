fn main() {
    let llueve = true;
    let hace_viento = false;
    let temperatura = 6;
    let option_despierto = true;
    if !option_despierto {
        println!("Déjalo dormir.");
    } else if llueve && hace_viento {
        println!("Vuelta corta a la manzana.");
    } else if llueve || temperatura < 5 {
        println!("Paseo con paraguas y abrigo.");
    } else {
        println!("Paseo largo hasta el parque.");
    }
    let buen_dia =
        !llueve && !hace_viento && temperatura >= 10;
    println!("Buen día para la playa: {buen_dia}");
}
