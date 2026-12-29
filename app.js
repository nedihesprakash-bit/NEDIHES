function openModal(id) { const el = document.getElementById(id); if (el) el.classList.add('show'); }
function closeModal(id) { const el = document.getElementById(id); if (el) el.classList.remove('show'); }
document.querySelectorAll('.modal-backdrop').forEach(backdrop => {
  backdrop.addEventListener('click', event => { if (event.target === backdrop) backdrop.classList.remove('show'); });
});
document.addEventListener('keydown', event => { if (event.key === 'Escape') document.querySelectorAll('.modal-backdrop.show').forEach(m => m.classList.remove('show')); });
function openAddEmployee() {
  const form = document.getElementById('employee-form');
  form.reset();
  form.action = '/employees/add';
  document.getElementById('employee-modal-title').textContent = 'Add employee';
  document.getElementById('employee-code').disabled = false;
  document.getElementById('employee-code').required = true;
  openModal('employee-modal');
}
function editEmployee(id, name, email, phone, department, designation, joiningDate, status) {
  const form = document.getElementById('employee-form');
  form.action = `/employees/${id}/edit`;
  document.getElementById('employee-modal-title').textContent = 'Edit employee';
  document.getElementById('employee-code').value = '';
  document.getElementById('employee-code').disabled = true;
  document.getElementById('employee-code').required = false;
  document.getElementById('employee-name').value = name;
  document.getElementById('employee-email').value = email;
  document.getElementById('employee-phone').value = phone;
  document.getElementById('employee-department').value = department;
  document.getElementById('employee-designation').value = designation;
  document.getElementById('employee-joining').value = joiningDate;
  document.getElementById('employee-status').value = status;
  openModal('employee-modal');
}
document.querySelectorAll('[data-reset-form]').forEach(form => form.addEventListener('reset', () => setTimeout(() => form.action = '/employees/add', 0)));
