// UZDEVUMS: Salūzušās kāpnes
// PUNKTI: 20
// GRĀMATA: 18
// MĒRĶIS: Ar loop uzkāp pa 20 pakāpieniem, lecot pa trim pakāpieniem uzreiz. 9.
// pakāpiens ir salūzis: izlaid to ar continue. Kad esi augšā, apstājies
// ar break un saskaiti lēcienus.
// SAGAIDĀMS:
// 1. lēciens: 3. pakāpiens
// 2. lēciens: 6. pakāpiens
// 9. pakāpiens ir salūzis, lec vēlreiz
// 3. lēciens: 12. pakāpiens
// 4. lēciens: 15. pakāpiens
// 5. lēciens: 18. pakāpiens
// Augšā! Uz 21. pakāpiena
// Lēcieni kopā: 6
// BEIGAS
fn main() {
    let augstakais = 20;
    let mut solis = 0;
    loop {
        solis += 3;
        // TODO: izlaid 9. pakāpienu, skaiti lēcienus, apstājies augšā.
        if solis >= augstakais {
            break;
        }
    }
    println!("{solis}");
}
