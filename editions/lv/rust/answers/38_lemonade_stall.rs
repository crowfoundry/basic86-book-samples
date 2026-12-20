struct Galdins {
    glazes: u32,
    nauda: u32,
    pardots: u32,
}

fn pardot(
    galdins: &mut Galdins,
    vajag: u32,
    cena: u32,
) {
    if vajag <= galdins.glazes {
        galdins.glazes -= vajag;
        galdins.nauda += vajag * cena;
        galdins.pardots += vajag;
        println!("Pārdotas {vajag} glāzes");
    } else {
        println!(
            "Tikai {} glāzes, nevar pārdot {vajag}",
            galdins.glazes
        );
    }
}

fn papildinat(
    galdins: &mut Galdins,
    glazes: u32,
    izmaksas: u32,
) {
    if izmaksas <= galdins.nauda {
        galdins.glazes += glazes;
        galdins.nauda -= izmaksas;
        println!(
            "Nopērk {glazes} glāzes par {izmaksas} c"
        );
    } else {
        println!("Nepietiek naudas jaunām glāzēm");
    }
}

fn main() {
    let mut galdins = Galdins {
        glazes: 10,
        nauda: 0,
        pardots: 0,
    };
    pardot(&mut galdins, 4, 50);
    pardot(&mut galdins, 3, 50);
    pardot(&mut galdins, 5, 50);
    papildinat(&mut galdins, 12, 400);
    papildinat(&mut galdins, 12, 300);
    pardot(&mut galdins, 5, 50);
    pardot(&mut galdins, 6, 50);
    println!("Glāzes palikušas: {}", galdins.glazes);
    println!("Glāzes pārdotas: {}", galdins.pardots);
    println!("Kasē: {} c", galdins.nauda);
}
