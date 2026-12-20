fn sadalit(
    visi: i32,
    suni: i32,
) -> Result<i32, String> {
    if suni == 0 {
        let kapec = "nav neviena suņa, ar ko dalīties";
        return Err(String::from(kapec));
    }
    Ok(visi / suni)
}

fn main() {
    match sadalit(12, 3) {
        Ok(katram) => {
            println!("Katram sunim {katram}.");
        }
        Err(kapec) => println!("Nē: {kapec}."),
    }
    match sadalit(12, 0) {
        Ok(katram) => {
            println!("Katram sunim {katram}.");
        }
        Err(kapec) => println!("Nē: {kapec}."),
    }
}
