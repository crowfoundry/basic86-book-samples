struct Kiosk {
    muggar: u32,
    kontanter: u32,
    salda: u32,
}

fn salj(kiosk: &mut Kiosk, onskat: u32, pris: u32) {
    if onskat <= kiosk.muggar {
        kiosk.muggar -= onskat;
        kiosk.kontanter += onskat * pris;
        kiosk.salda += onskat;
        println!("Sålde {onskat} muggar");
    } else {
        println!(
            "Bara {} kvar, kan inte sälja {onskat}",
            kiosk.muggar
        );
    }
}

fn fyll_pa(
    kiosk: &mut Kiosk,
    muggar: u32,
    kostnad: u32,
) {
    if kostnad <= kiosk.kontanter {
        kiosk.muggar += muggar;
        kiosk.kontanter -= kostnad;
        println!(
            "Fyllde på {muggar} muggar för {kostnad} c"
        );
    } else {
        println!("För lite pengar i kassan");
    }
}

fn main() {
    let mut kiosk = Kiosk {
        muggar: 10,
        kontanter: 0,
        salda: 0,
    };
    salj(&mut kiosk, 4, 50);
    salj(&mut kiosk, 3, 50);
    salj(&mut kiosk, 5, 50);
    fyll_pa(&mut kiosk, 12, 400);
    fyll_pa(&mut kiosk, 12, 300);
    salj(&mut kiosk, 5, 50);
    salj(&mut kiosk, 6, 50);
    println!("Muggar kvar: {}", kiosk.muggar);
    println!("Sålda muggar: {}", kiosk.salda);
    println!("Kassa: {} c", kiosk.kontanter);
}
