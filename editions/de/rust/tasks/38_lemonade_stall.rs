// AUFGABE: Der Limonadenstand
// PUNKTE: 25
// BUCH: 30
// ZIEL: Mach verkaufen() und auffuellen() fertig, die sich den Stand mit &mut
// ausleihen. Für einen Verkauf braucht es genug Becher, fürs Nachkaufen
// genug Geld in der Kasse. Spiel in main den Nachmittag durch und gib
// die übrigen Becher, die verkauften Becher und die Kasse aus.
// ERWARTET:
// 4 Becher verkauft
// 3 Becher verkauft
// Nur 3 da, 5 sind zu viel
// Zu wenig Geld zum Nachkaufen
// 12 Becher nachgekauft: 300 c
// 5 Becher verkauft
// 6 Becher verkauft
// Becher übrig: 4
// Becher verkauft: 18
// Kasse: 600 c
// ENDE
struct Stand {
    becher: u32,
    kasse: u32,
    verkauft: u32,
}

fn verkaufen(stand: &mut Stand, gewuenscht: u32, preis: u32) {
    // TODO: nur verkaufen, wenn genug Becher da sind, und das auch sagen.
    stand.becher -= gewuenscht;
    stand.kasse += gewuenscht * preis;
    println!("{gewuenscht} Becher verkauft");
}

// TODO: auffuellen(stand, becher, kosten)

fn main() {
    let mut stand = Stand { becher: 10, kasse: 0, verkauft: 0 };
    verkaufen(&mut stand, 4, 50);
    verkaufen(&mut stand, 3, 50);
    // TODO: 5 verkaufen, 12 für 400 c nachkaufen, 12 für 300 c nachkaufen, 5 verkaufen, 6 verkaufen.
    println!("Becher übrig: {}", stand.becher);
    println!("Becher verkauft: {}", stand.verkauft);
    println!("Kasse: {} c", stand.kasse);
}
