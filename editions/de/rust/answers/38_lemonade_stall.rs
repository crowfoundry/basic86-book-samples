struct Stand {
    becher: u32,
    kasse: u32,
    verkauft: u32,
}

fn verkaufen(
    stand: &mut Stand,
    gewuenscht: u32,
    preis: u32,
) {
    if gewuenscht <= stand.becher {
        stand.becher -= gewuenscht;
        stand.kasse += gewuenscht * preis;
        stand.verkauft += gewuenscht;
        println!("{gewuenscht} Becher verkauft");
    } else {
        println!(
            "Nur {} da, {gewuenscht} sind zu viel",
            stand.becher
        );
    }
}

fn auffuellen(
    stand: &mut Stand,
    becher: u32,
    kosten: u32,
) {
    if kosten <= stand.kasse {
        stand.becher += becher;
        stand.kasse -= kosten;
        println!(
            "{becher} Becher nachgekauft: {kosten} c"
        );
    } else {
        println!("Zu wenig Geld zum Nachkaufen");
    }
}

fn main() {
    let mut stand = Stand {
        becher: 10,
        kasse: 0,
        verkauft: 0,
    };
    verkaufen(&mut stand, 4, 50);
    verkaufen(&mut stand, 3, 50);
    verkaufen(&mut stand, 5, 50);
    auffuellen(&mut stand, 12, 400);
    auffuellen(&mut stand, 12, 300);
    verkaufen(&mut stand, 5, 50);
    verkaufen(&mut stand, 6, 50);
    println!("Becher übrig: {}", stand.becher);
    println!("Becher verkauft: {}", stand.verkauft);
    println!("Kasse: {} c", stand.kasse);
}
