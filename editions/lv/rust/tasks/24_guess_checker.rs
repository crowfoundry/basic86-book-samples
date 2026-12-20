// UZDEVUMS: Minējumu pārbaudītājs
// PUNKTI: 10
// GRĀMATA: 21
// MĒRĶIS: Slepenais skaitlis ir 43. Pārbaudi minējumus 50, 25, 37, 44 un 43 un
// katram pasaki: par maz, par daudz vai pareizi.
// SAGAIDĀMS:
// 50: par daudz
// 25: par maz
// 37: par maz
// 44: par daudz
// 43: pareizi!
// BEIGAS
fn parbaudit(minejums: i32, noslepums: i32) {
    // TODO: trīs atbildes, nevis viena.
    println!("{minejums}: {}", minejums == noslepums);
}

fn main() {
    let noslepums = 43;
    parbaudit(50, noslepums);
}
