fn dela(alla: i32, hundar: i32)
    -> Result<i32, String> {
    if hundar == 0 {
        let varfor = "det finns inga hundar";
        return Err(String::from(varfor));
    }
    Ok(alla / hundar)
}

fn main() {
    match dela(12, 3) {
        Ok(vardera) => {
            println!("Varje hund får {vardera}.");
        }
        Err(varfor) => println!("Nej: {varfor}."),
    }
    match dela(12, 0) {
        Ok(vardera) => {
            println!("Varje hund får {vardera}.");
        }
        Err(varfor) => println!("Nej: {varfor}."),
    }
}
