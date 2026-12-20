fn teilen(
    alle: i32,
    hunde: i32,
) -> Result<i32, String> {
    if hunde == 0 {
        let warum = "es gibt keine Hunde zum Teilen";
        return Err(String::from(warum));
    }
    Ok(alle / hunde)
}

fn main() {
    match teilen(12, 3) {
        Ok(jeder) => println!("Jeder kriegt {jeder}."),
        Err(warum) => println!("Nein: {warum}."),
    }
    match teilen(12, 0) {
        Ok(jeder) => println!("Jeder kriegt {jeder}."),
        Err(warum) => println!("Nein: {warum}."),
    }
}
