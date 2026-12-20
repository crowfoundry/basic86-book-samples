fn dividi(tutti: i32, cani: i32)
    -> Result<i32, String> {
    if cani == 0 {
        let motivo = "nessun cane con cui dividere";
        return Err(String::from(motivo));
    }
    Ok(tutti / cani)
}

fn main() {
    match dividi(12, 3) {
        Ok(ciascuno) =>
            println!("Ne toccano {ciascuno} a cane."),
        Err(motivo) => println!("No: {motivo}."),
    }
    match dividi(12, 0) {
        Ok(ciascuno) =>
            println!("Ne toccano {ciascuno} a cane."),
        Err(motivo) => println!("No: {motivo}."),
    }
}
