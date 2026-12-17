
import streamlit as st
from pathlib import Path

from src.models.f1_team import F1Team
from src.database.database import Database
from src.services.f1_team_service import F1TeamService


# PAGE CONFIGURATION

st.set_page_config(
    page_title="F1 Management System",
    layout="wide"
)


# DATABASE CONNECTION

@st.cache_resource
def get_database():
    return Database()


database = get_database()


# SESSION STATE

if "service" not in st.session_state:

    teams = database.get_teams()

    if teams:
        saved_team = teams[0]
        team = F1Team(saved_team["name"])

        service = F1TeamService(
            team,
            database,
            team_id=saved_team["id"]
        )

        service.load_from_database()
        st.session_state.service = service

    else:
        st.session_state.service = None


# CUSTOM DESIGN

st.markdown("""
<style>
.stApp {
    background: #090D12;
    color: #FFFFFF;
}

section[data-testid="stSidebar"] {
    background: #111820;
    border-right: 1px solid #333B45;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1500px;
}

h1, h2, h3, p, label {
    color: #FFFFFF;
}

h1 {
    font-style: italic;
    font-weight: 900;
}

[data-testid="stMetric"] {
    background: #151D27;
    border: 1px solid #343D49;
    border-radius: 10px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #D71920;
    color: white;
    border: 1px solid #D71920;
    border-radius: 5px;
    font-weight: bold;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #A91118;
    color: white;
    border-color: #A91118;
}

hr {
    border-color: #343D49;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #111820;
    border-color: #343D49;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR

with st.sidebar:

    st.markdown(
        "<h1 style='color:#D71920;'>F1</h1>",
        unsafe_allow_html=True
    )

    st.markdown("## MANAGEMENT")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Team",
            "Drivers",
            "Cars",
            "Components",
            "Analytics"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.caption("F1 MANAGEMENT SYSTEM")
    st.caption("Version 1.0.0")


# HEADER

st.markdown(
    """
    <h1 style='margin-bottom:0;'>F1 MANAGEMENT SYSTEM</h1>
    <p style='color:#AAB4C2;'>TEAM OPERATIONS CENTRE</p>
    """,
    unsafe_allow_html=True
)

st.divider()

service = st.session_state.service


# DASHBOARD

if page == "Dashboard":

    st.subheader("Team Dashboard")

    if service is None:

        st.info("Create your team to begin managing your F1 operations.")

        with st.form("create_team_form"):

            team_name = st.text_input("Team name")
            submitted = st.form_submit_button("CREATE TEAM")

            if submitted:

                if not team_name.strip():
                    st.warning("Enter a team name.")

                else:
                    try:
                        team = F1Team(team_name)
                        service = F1TeamService(team, database)

                        st.session_state.service = service

                        st.success("Team created successfully!")
                        st.rerun()

                    except Exception as error:
                        st.error(str(error))

    else:

        drivers = service.team.drivers
        cars = service.team.cars

        components = [
            component
            for car in cars
            for component in car.components
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric("DRIVERS", len(drivers))
        col2.metric("CARS", len(cars))
        col3.metric("COMPONENTS", len(components))

        st.divider()

        left, centre, right = st.columns(
            [1, 2.2, 1],
            gap="medium"
        )

        with left:

            st.markdown("### TEAM INFORMATION")

            with st.container(border=True):
                st.markdown(f"**{service.team.name}**")
                st.caption("Registered Formula 1 team")

            st.markdown("### DRIVER OVERVIEW")

            with st.container(border=True):

                if drivers:
                    for driver in drivers:
                        st.write(driver.name)
                        st.caption(
                            f"Number: {driver.number} | "
                            f"Points: {driver.points}"
                        )
                        st.divider()
                else:
                    st.caption("No drivers registered yet.")

            st.markdown("### CAR CONDITION")

            with st.container(border=True):

                if cars:
                    for car in cars:
                        st.write(f"**{car.model}**")

                        if car.check_car():
                            st.success("Ready")
                        else:
                            st.warning("Not ready")
                else:
                    st.caption("No cars registered yet.")

        with centre:

            st.markdown("### TEAM CAR OVERVIEW")

            image_path = (
                Path(__file__).resolve().parents[2]
                / "assets"
                / "f1_car_visual.png"
            )

            if image_path.exists():
                st.image(str(image_path), width="stretch")
            else:
                st.warning(
                    "Place f1_car_visual.png inside the assets folder."
                )

            st.caption("F1 car visualisation")

        with right:

            st.markdown("### PERFORMANCE")

            with st.container(border=True):

                if drivers:
                    points_data = {
                        "Driver": [driver.name for driver in drivers],
                        "Points": [driver.points for driver in drivers]
                    }

                    st.bar_chart(
                        points_data,
                        x="Driver",
                        y="Points"
                    )
                else:
                    st.caption("Driver statistics will appear here.")

            st.markdown("### COMPONENT HEALTH")

            with st.container(border=True):

                if components:
                    for component in components:
                        st.write(component.name)

                        if component.check_condition():
                            st.success("Good")
                        else:
                            st.error("Damaged")
                else:
                    st.caption("No components recorded yet.")


# DRIVERS PAGE

elif page == "Drivers":

    st.subheader("Driver Management")

    if service is None:

        st.warning("Create a team before adding drivers.")

    else:

        st.markdown("### REGISTER NEW DRIVER")

        with st.form("add_driver_form"):

            driver_name = st.text_input("Driver name")

            driver_number = st.number_input(
                "Driver racing number",
                min_value=1,
                max_value=99,
                step=1
            )

            submitted = st.form_submit_button("ADD DRIVER")

            if submitted:
                try:
                    service.add_driver(
                        driver_name,
                        int(driver_number)
                    )

                    st.success("Driver added successfully!")
                    st.rerun()

                except (ValueError, TypeError) as error:
                    st.error(str(error))

        st.divider()

        st.markdown("### REGISTERED DRIVERS")

        drivers = service.team.drivers

        if drivers:

            for driver in drivers:

                with st.container(border=True):

                    col1, col2, col3 = st.columns(3)

                    col1.write(f"**{driver.name}**")
                    col2.write(f"Number: {driver.number}")
                    col3.metric("Points", driver.points)

            st.divider()

            st.markdown("### UPDATE DRIVER POINTS")

            selected_driver_index = st.selectbox(
                "Select driver",
                range(len(drivers)),
                format_func=lambda index: drivers[index].name
            )

            selected_driver = drivers[selected_driver_index]

            points_to_add = st.number_input(
                "Points to add",
                min_value=0,
                step=1
            )

            if st.button("UPDATE POINTS"):

                if points_to_add > 0:

                    try:
                        service.update_driver_points(
                            selected_driver,
                            int(points_to_add)
                        )

                        st.success("Driver points updated!")
                        st.rerun()

                    except (ValueError, TypeError) as error:
                        st.error(str(error))

                else:
                    st.warning("Enter points greater than zero.")

        else:
            st.info("No drivers registered yet.")

# CARS PAGE

elif page == "Cars":

    st.subheader("Car Management")

    if service is None:
        st.warning("Create a team before registering cars.")

    else:

        st.markdown("### REGISTER NEW CAR")

        with st.form("add_car_form"):

            car_model = st.text_input("Car model")
            submitted = st.form_submit_button("ADD CAR")

            if submitted:
                try:
                    service.add_car(car_model)

                    st.success("Car registered successfully!")
                    st.rerun()

                except (ValueError, TypeError) as error:
                    st.error(str(error))

        st.divider()
        st.markdown("### REGISTERED CARS")

        cars = service.team.cars

        if cars:

            for car in cars:

                with st.container(border=True):

                    st.markdown(f"### {car.model}")

                    col1, col2 = st.columns(2)

                    col1.metric("COMPONENTS", len(car.components))

                    if car.check_car():
                        col2.success("CAR READY")
                    else:
                        col2.warning("CAR NOT READY")

                    st.caption("Installed components:")

                    if car.components:
                        for component in car.components:
                            st.write(
                                f"- {component.name}: "
                                f"{component.condition}"
                            )
                    else:
                        st.caption("No components installed.")

        else:
            st.info("No cars registered yet.")


# COMPONENTS PAGE

elif page == "Components":

    st.subheader("Component Management")

    if service is None:

        st.warning("Create a team before managing components.")

    elif not service.team.cars:

        st.warning("Register a car before adding components.")

    else:

        cars = service.team.cars

        # SELECT CAR USING ITS POSITION IN THE TEAM LIST

        selected_car_index = st.selectbox(
            "Select car",
            range(len(cars)),
            format_func=lambda index: cars[index].model,
            key="component_car_selection"
        )

        selected_car = cars[selected_car_index]

        st.divider()
        st.markdown("### ADD COMPONENT")

        with st.form("add_component_form"):

            component_name = st.text_input("Component name")

            condition = st.selectbox(
                "Initial condition",
                ["Good", "Damaged"]
            )

            submitted = st.form_submit_button("ADD COMPONENT")

            if submitted:
                try:
                    service.add_component(
                        selected_car,
                        component_name,
                        condition
                    )

                    st.success("Component added successfully!")
                    st.rerun()

                except (ValueError, TypeError) as error:
                    st.error(str(error))

        st.divider()
        st.markdown("### INSTALLED COMPONENTS")

        components = selected_car.components

        if components:

            for component in components:

                with st.container(border=True):

                    col1, col2 = st.columns(2)

                    col1.write(f"**{component.name}**")

                    if component.check_condition():
                        col2.success("GOOD")
                    else:
                        col2.error("DAMAGED")

            damaged_components = [
                component
                for component in components
                if not component.check_condition()
            ]

            if damaged_components:

                st.divider()
                st.markdown("### REPLACE COMPONENT")

                selected_component_index = st.selectbox(
                    "Select damaged component",
                    range(len(damaged_components)),
                    format_func=lambda index: damaged_components[index].name,
                    key="damaged_component_selection"
                )

                selected_component = damaged_components[
                    selected_component_index
                ]

                if st.button("REPLACE COMPONENT"):

                    try:
                        service.replace_component(
                            selected_car,
                            selected_component
                        )

                        st.success("Component replaced successfully!")
                        st.rerun()

                    except (ValueError, TypeError) as error:
                        st.error(str(error))

            else:
                st.success(
                    "All installed components are in good condition."
                )

        else:
            st.info("No components installed on this car yet.")


# TEAM PAGE

elif page == "Team":

    st.subheader("Team Information")

    if service is None:
        st.warning("Create a team first.")

    else:
        st.write(f"Team name: **{service.team.name}**")
        st.write(
            f"Registered drivers: {len(service.team.drivers)}"
        )
        st.write(
            f"Registered cars: {len(service.team.cars)}"
        )


# ANALYTICS PAGE

elif page == "Analytics":

    st.subheader("Performance Analytics")

    if service is None:
        st.warning("Create a team to view analytics.")

    else:

        drivers = service.team.drivers

        if drivers:

            st.markdown("### DRIVER POINTS")

            points_data = {
                "Driver": [driver.name for driver in drivers],
                "Points": [driver.points for driver in drivers]
            }

            st.bar_chart(
                points_data,
                x="Driver",
                y="Points"
            )

        else:
            st.info(
                "Add drivers to generate performance analytics."
            )

        st.divider()
        st.markdown("### CAR READINESS")

        for car in service.team.cars:

            if car.check_car():
                st.success(f"{car.model}: Ready")
            else:
                st.warning(f"{car.model}: Not ready")

