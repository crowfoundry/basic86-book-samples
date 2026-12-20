struct Puesto {
    vasos: u32,
    efectivo: u32,
    vendidos: u32,
}

fn vender(
    puesto: &mut Puesto,
    pedidos: u32,
    precio: u32,
) {
    if pedidos <= puesto.vasos {
        puesto.vasos -= pedidos;
        puesto.efectivo += pedidos * precio;
        puesto.vendidos += pedidos;
        println!("Vendo {pedidos} vasos");
    } else {
        println!(
            "Solo quedan {} vasos, no vendo {pedidos}",
            puesto.vasos
        );
    }
}

fn reponer(
    puesto: &mut Puesto,
    vasos: u32,
    gasto: u32,
) {
    if gasto <= puesto.efectivo {
        puesto.vasos += vasos;
        puesto.efectivo -= gasto;
        println!(
            "Repongo {vasos} vasos por {gasto} c"
        );
    } else {
        println!("No hay dinero para reponer");
    }
}

fn main() {
    let mut puesto = Puesto {
        vasos: 10,
        efectivo: 0,
        vendidos: 0,
    };
    vender(&mut puesto, 4, 50);
    vender(&mut puesto, 3, 50);
    vender(&mut puesto, 5, 50);
    reponer(&mut puesto, 12, 400);
    reponer(&mut puesto, 12, 300);
    vender(&mut puesto, 5, 50);
    vender(&mut puesto, 6, 50);
    println!("Vasos que quedan: {}", puesto.vasos);
    println!("Vasos vendidos: {}", puesto.vendidos);
    println!("Efectivo: {} c", puesto.efectivo);
}
