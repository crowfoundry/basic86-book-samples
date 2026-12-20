// RETO: La escalera rota
// PUNTOS: 20
// LIBRO: 18
// OBJETIVO: Sube 20 escalones de tres en tres con loop. El escalón 9 está roto:
// sáltalo con continue. Para con break al llegar arriba y cuenta los
// saltos.
// ESPERADO:
// Salto 1: escalón 3
// Salto 2: escalón 6
// Escalón 9 roto, salta otra vez
// Salto 3: escalón 12
// Salto 4: escalón 15
// Salto 5: escalón 18
// Arriba en el escalón 21
// 6 saltos
// FIN
fn main() {
    let tope = 20;
    let mut paso = 0;
    loop {
        paso += 3;
        // TODO: salta el escalón 9, cuenta los saltos, para arriba.
        if paso >= tope {
            break;
        }
    }
    println!("{paso}");
}
