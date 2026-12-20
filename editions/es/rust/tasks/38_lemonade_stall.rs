// RETO: El puesto de limonada
// PUNTOS: 25
// LIBRO: 30
// OBJETIVO: Termina vender() y reponer(), que toman prestado el puesto con &mut.
// Una venta necesita vasos suficientes; reponer necesita dinero
// suficiente. Haz la tarde en main e imprime los vasos que quedan, los
// vendidos y el efectivo.
// ESPERADO:
// Vendo 4 vasos
// Vendo 3 vasos
// Solo quedan 3 vasos, no vendo 5
// No hay dinero para reponer
// Repongo 12 vasos por 300 c
// Vendo 5 vasos
// Vendo 6 vasos
// Vasos que quedan: 4
// Vasos vendidos: 18
// Efectivo: 600 c
// FIN
struct Puesto {
    vasos: u32,
    efectivo: u32,
    vendidos: u32,
}

fn vender(puesto: &mut Puesto, pedidos: u32, precio: u32) {
    // TODO: vende solo si hay vasos suficientes, y dilo.
    puesto.vasos -= pedidos;
    puesto.efectivo += pedidos * precio;
    println!("Vendo {pedidos} vasos");
}

// TODO: reponer(puesto, vasos, gasto)

fn main() {
    let mut puesto = Puesto { vasos: 10, efectivo: 0, vendidos: 0 };
    vender(&mut puesto, 4, 50);
    vender(&mut puesto, 3, 50);
    // TODO: vende 5, repón 12 por 400 c, repón 12 por 300 c, vende 5, vende 6.
    println!("Vasos que quedan: {}", puesto.vasos);
    println!("Vasos vendidos: {}", puesto.vendidos);
    println!("Efectivo: {} c", puesto.efectivo);
}
