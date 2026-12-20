struct Banco {
    bicchieri: u32,
    soldi: u32,
    venduti: u32,
}

fn vendi(
    banco: &mut Banco,
    richiesti: u32,
    prezzo: u32,
) {
    if richiesti <= banco.bicchieri {
        banco.bicchieri -= richiesti;
        banco.soldi += richiesti * prezzo;
        banco.venduti += richiesti;
        println!("Venduti {richiesti} bicchieri");
    } else {
        println!(
            "Ne restano {}, non ne vendo {richiesti}",
            banco.bicchieri
        );
    }
}

fn rifornisci(
    banco: &mut Banco,
    bicchieri: u32,
    costo: u32,
) {
    if costo <= banco.soldi {
        banco.bicchieri += bicchieri;
        banco.soldi -= costo;
        println!(
            "Altri {bicchieri} bicchieri per {costo} c"
        );
    } else {
        println!("Non bastano i soldi per rifornire");
    }
}

fn main() {
    let mut banco = Banco {
        bicchieri: 10,
        soldi: 0,
        venduti: 0,
    };
    vendi(&mut banco, 4, 50);
    vendi(&mut banco, 3, 50);
    vendi(&mut banco, 5, 50);
    rifornisci(&mut banco, 12, 400);
    rifornisci(&mut banco, 12, 300);
    vendi(&mut banco, 5, 50);
    vendi(&mut banco, 6, 50);
    println!("Bicchieri rimasti: {}", banco.bicchieri);
    println!("Bicchieri venduti: {}", banco.venduti);
    println!("Cassa: {} c", banco.soldi);
}
