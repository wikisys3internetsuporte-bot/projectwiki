document.addEventListener('DOMContentLoaded', function(){
  try{
    // Remove header site title text
    var headerTitle = document.querySelector('.md-header__title');
    if(headerTitle) headerTitle.style.display = 'none';

    // Prevent duplicated page title between sidebar and main H1
    var mainH1 = document.querySelector('.md-typeset h1');
    // Hide any sidebar title that contains 'SYS3' or site name
    var sidebarTitles = document.querySelectorAll('.md-sidebar .md-nav__title');
    sidebarTitles.forEach(function(st){
      try{
        var txt = st.textContent.trim().toLowerCase();
        if(txt.indexOf('sys3') !== -1 || txt.indexOf('wiki') !== -1 || txt.indexOf('corporativa') !== -1){
          st.style.display = 'none';
        }
        // also if it matches H1, hide
        if(mainH1 && txt === mainH1.textContent.trim().toLowerCase()){
          st.style.display = 'none';
        }
      }catch(e){}
    });

    // Hide any first sidebar link that duplicates the H1
    if(mainH1){
      var allLinks = document.querySelectorAll('.md-sidebar .md-nav__list .md-nav__link');
      allLinks.forEach(function(ln){
        try{
          var ltxt = ln.textContent.trim();
          if(ltxt === mainH1.textContent.trim()) ln.style.display = 'none';
        }catch(e){}
      });
    }

    // Make search button toggle input visibility
    var search = document.querySelector('.md-search');
    if(search){
      var btn = search.querySelector('.md-search__button');
      var input = search.querySelector('.md-search__input');
      if(btn && input){
        btn.addEventListener('click', function(e){
          e.preventDefault();
          // Toggle visibility
          var opening = !search.classList.contains('active');
          if(opening){
            search.classList.add('active');
            input.focus();
          }else{
            // if input has text, submit form (perform search)
            if(input.value && input.value.trim().length>0){
              // Material search form uses a form ancestor; find and submit
              var form = input.closest('form');
              if(form) form.submit();
            } else {
              search.classList.remove('active');
            }
          }
        });

        // Close on ESC or click outside
        document.addEventListener('keydown', function(ev){
          if(ev.key === 'Escape' && search.classList.contains('active')){
            search.classList.remove('active');
            input.blur();
          }
        });
        document.addEventListener('click', function(ev){
          if(!search.contains(ev.target) && search.classList.contains('active')){
            // if input empty, close; if not, keep open
            if(!input.value || input.value.trim().length===0) search.classList.remove('active');
          }
        });
      }
    }

    // Removed hamburger menu: keep navigation as blue strip across top for now
  }catch(e){console.warn('ui-fixes error', e)}
});
