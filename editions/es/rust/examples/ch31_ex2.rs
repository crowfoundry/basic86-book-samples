struct Miembro {
    nombre: String,
    tareas: Vec<u32>,
}

impl Miembro {
    fn nuevo(nombre: &str) -> Miembro {
        Miembro {
            nombre: String::from(nombre),
            tareas: Vec::new(),
        }
    }

    fn resolver(&mut self, puntos: u32) {
        self.tareas.push(puntos);
    }

    fn puntos(&self) -> u32 {
        let mut suma = 0;
        for p in &self.tareas {
            suma += *p;
        }
        suma
    }
}

fn main() {
    let mut pia = Miembro::nuevo("Pía");
    pia.resolver(10);
    pia.resolver(25);
    pia.resolver(15);
    let resueltos = pia.tareas.len();
    let puntos = pia.puntos();
    println!("{} tiene {puntos} puntos", pia.nombre);
    println!("de {resueltos} tareas.");
}
