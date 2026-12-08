from database import Base, engine

import model.department
import model.student

Base.metadata.create_all(engine)
