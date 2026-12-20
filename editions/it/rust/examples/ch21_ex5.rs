// Stampa lo striscione di stelle del club.
// Nove stelle entrano nella finestra del club.
// Una riga più lunga potrebbe uscire dal bordo.
fn striscione(larghezza: i32) {
    for _ in 0..larghezza {
        print!("*");
    }
    println!(); /* chiude la riga */
}

fn main() {
    striscione(9); // 9 sta nella finestra del club
    // spento: troppo largo per lo schermo dello ZM-801
    // striscione(80);
}
