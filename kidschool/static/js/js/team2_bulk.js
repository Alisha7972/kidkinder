const checkboxes = document.querySelectorAll('.member_checkbox');
const selectedCount = document.getElementById('selected_count');
const goButton = document.getElementById('go_button');
const actionSelect = document.getElementById('action_select');
const form = document.getElementById('member_form');

function updateSelected() {
    const selected = document.querySelectorAll('member_checkbox:checked').length;
    const total = checkboxes.length;
    selectedCount.textContent = `${selected} of ${total} selected`;
}

checkboxes.forEach(cb => cb.addEventListener('change', updateSelected));

goButton.addEventListener('click', () => {
    const action = actionSelect.value;
    if(!action){
        alert('Please select an action!');
        return;
    }

    const selected = Array.from(document.querySelectorAll('member_checkbox:checked')).map(cb => cb.value);
    if(selected.length === 0){
        alert('No members selected! ');
        return;
    }

    const actionInput = document.createElement('input');
    actionInput.type = 'hidden';
    actionInput.name = 'action';
    actionInput.value = action;
    form.appendChild(actionInput);

    form.onsubmit();

});