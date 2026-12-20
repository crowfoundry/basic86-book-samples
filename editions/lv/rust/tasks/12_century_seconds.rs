// UZDEVUMS: Gadsimts sekundēs
// PUNKTI: 15
// GRĀMATA: 13
// MĒRĶIS: Izrēķini, cik sekunžu ir gadā un cik simt gados. Gadsimts i32
// neietilpst: izvēlies tipu, kurā tas ietilpst.
// SAGAIDĀMS:
// Gadā: 31536000 sekundes
// Gadsimtā: 3153600000 sekundes
// BEIGAS
fn main() {
    let sekundes_gada: i32 = 365 * 24 * 60 * 60;
    println!("Gadā: {sekundes_gada} sekundes");
    // TODO: gadsimtam abām kastēm vajag lielāku tipu.
}
