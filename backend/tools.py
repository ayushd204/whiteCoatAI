from langchain_core.tools import tool
from datetime import datetime, timedelta

appointments_db = {}
appointment_counter = 0

@tool
def check_availability(date: str, time: str, duration_minutes: int = 30) -> str:
    """
    Check if a specific time slot is available for scheduling an appointment.    
    This tool validates the requested date and time against business. It checks if the slot is in the past, falls on weekends, is outside
    business hours (9 AM - 5 PM, Monday-Friday), or conflicts with existing appointments.
    Returns:
        A string message indicating whether the slot is available or the reason why it's not.
    """
    global appointments_db
    try:
        appointment_datetime = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
        
        # Edge cases
        if appointment_datetime < datetime.now():
            return f"Slot {date} {time} is in the past. Please choose a future time."
        
        if appointment_datetime.weekday() >= 5: 
            return f"{date} is a weekend. We're open Monday-Friday, 9 AM - 5 PM."
        
        if appointment_datetime.hour < 9 or appointment_datetime.hour >= 17:
            return f"Time {time} is outside business hours (9 AM - 5 PM)."
        
        # Check for conflicts with existing appointments
        end_time = appointment_datetime + timedelta(minutes=duration_minutes)
        
        for appt_id, appt in appointments_db.items():
            appt_start = datetime.fromisoformat(appt['start_time'])
            appt_end = datetime.fromisoformat(appt['end_time'])
            
            # Check for overlap
            if (appointment_datetime < appt_end and end_time > appt_start):
                return f"Conflict with existing appointment at {appt_start.strftime('%Y-%m-%d %H:%M')}."
        
        return f"Time slot {date} {time} is available for {duration_minutes} minutes."
    
    except ValueError as e:
        return f"Invalid date/time format. Use YYYY-MM-DD for date and HH:MM for time. Error: {str(e)}"

@tool
def schedule_appointment(
    patient_name: str,
    patient_email: str,
    date: str,
    time: str,
    duration_minutes: int = 30,
    appointment_type: str = "General Consultation",
    notes: str = ""
    ) -> str:
    """
    This tool creates a new appointment in the system after checking availability.
    It generates a unique appointment ID and stores the appointment data. 
    Returns an error message if the slot is unavailable or if there's a validation error.
    """
    global appointment_counter, appointments_db
    
    try:
        appointment_datetime = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
        end_datetime = appointment_datetime + timedelta(minutes=duration_minutes)
        
        # Check availability first - inline the logic to avoid circular tool calls
        
        # Edge cases
        if appointment_datetime < datetime.now():
            return f"Cannot schedule appointment: Slot {date} {time} is in the past. Please choose a future time."
        
        if appointment_datetime.weekday() >= 5: 
            return f"Cannot schedule appointment: {date} is a weekend. We're open Monday-Friday, 9 AM - 5 PM."
        
        if appointment_datetime.hour < 9 or appointment_datetime.hour >= 17:
            return f"Cannot schedule appointment: Time {time} is outside business hours (9 AM - 5 PM)."
        
        # Check for conflicts with existing appointments
        for appt_id, appt in appointments_db.items():
            appt_start = datetime.fromisoformat(appt['start_time'])
            appt_end = datetime.fromisoformat(appt['end_time'])
            
            # Check for overlap
            if (appointment_datetime < appt_end and end_datetime > appt_start):
                return f"Cannot schedule appointment: Conflict with existing appointment at {appt_start.strftime('%Y-%m-%d %H:%M')}."
        
        # Generate unique appointment ID
        appointment_counter += 1
        appointment_id = str(appointment_counter)
        
        # Store appointment
        appointment_data = {
            'id': appointment_id,
            'patient_name': patient_name,
            'patient_email': patient_email,
            'start_time': appointment_datetime.isoformat(),
            'end_time': end_datetime.isoformat(),
            'duration_minutes': duration_minutes,
            'appointment_type': appointment_type,
            'notes': notes,
            'created_at': datetime.now().isoformat()
        }
        
        appointments_db[appointment_id] = appointment_data
        
        return f"""Appointment scheduled successfully!

        Appointment ID: {appointment_id}
        Patient: {patient_name}
        Date: {appointment_datetime.strftime('%B %d, %Y')}
        Time: {appointment_datetime.strftime('%I:%M %p')} - {end_datetime.strftime('%I:%M %p')}
        Type: {appointment_type}
        Duration: {duration_minutes} minutes"""
    
    except ValueError as e:
        return f"Error scheduling appointment: Invalid date/time format. Use YYYY-MM-DD for date and HH:MM for time. Error: {str(e)}"
    except Exception as e:
        return f"Error scheduling appointment: {str(e)}"

@tool
def list_appointments(date: str = None) -> str:
    """
    This tool retrieves and displays all appointments in the system. If a date is provided,
    it filters appointments to show only those scheduled for that specific date. Appointments
    are sorted chronologically by start time.
    Returns a formatted string listing all appointments with the following information for each:
    """
    global appointments_db
    if not appointments_db:
        return "No appointments scheduled."
    
    filtered_appointments = []
    if date:
        try:
            filter_date = datetime.strptime(date, "%Y-%m-%d").date()
            for appt in appointments_db.values():
                appt_date = datetime.fromisoformat(appt['start_time']).date()
                if appt_date == filter_date:
                    filtered_appointments.append(appt)
        except ValueError:
            return f"Invalid date format. Use YYYY-MM-DD."
    else:
        filtered_appointments = list(appointments_db.values())
    
    if not filtered_appointments:
        return f"No appointments found for {date if date else 'any date'}."
    
    # Sort by start time
    filtered_appointments.sort(key=lambda x: x['start_time'])
    
    result = f"Appointments ({len(filtered_appointments)} found):\n\n"
    for appt in filtered_appointments:
        start_time = datetime.fromisoformat(appt['start_time'])
        end_time = datetime.fromisoformat(appt['end_time'])
        result += f"{appt['id']}: {appt['patient_name']}\n"
        result += f"{start_time.strftime('%B %d, %Y at %I:%M %p')} - {end_time.strftime('%I:%M %p')}\n"
        result += f"Type: {appt['appointment_type']}\n"
        if appt['notes']:
            result += f"Notes: {appt['notes']}\n"
        result += "\n"
    
    return result

@tool
def cancel_appointment(appointment_id: str) -> str:
    """
    This tool removes an appointment from the system permanently. It first verifies
    that the appointment exists, then deletes it from the appointments database.
    Returns a confirmation message with the appointment details that were cancelled, including:
    """
    global appointments_db
    if appointment_id not in appointments_db:
        return f"Appointment {appointment_id} not found."
    
    appt = appointments_db[appointment_id]
    del appointments_db[appointment_id]
    
    return f"Appointment {appointment_id} for {appt['patient_name']} on {datetime.fromisoformat(appt['start_time']).strftime('%B %d, %Y at %I:%M %p')} has been cancelled."
